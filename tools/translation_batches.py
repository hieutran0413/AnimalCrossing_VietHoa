#!/usr/bin/env python3
"""Offline review queue. No translation generation or automatic persona assignment."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import translation_review as review

LEDGER = Path('docs/quality/translation_review_ledger.json')


def current_approval(record, src, dst, contract_hash):
    return (record.get('status') == 'context_reviewed'
            and record.get('src_sha256') == review.digest(src)
            and record.get('dst_sha256') == review.digest(dst)
            and record.get('contract_sha256') == contract_hash)


def context_snapshot(root, relative):
    """Bind context to full ordered source/destination content, not JSON whitespace."""
    _, _, sources, translations = review.pair(root, relative)
    rows = [(label, row['src'], translations[label].get('dst', ''))
            for label, row in sources.items()]
    return review.digest(json.dumps(rows, ensure_ascii=False))


def inventory(root, scope=''):
    ledger = review.read(root / LEDGER) if (root / LEDGER).exists() else {}
    contract_hash = review.digest((root / review.CONTRACT).read_text(encoding='utf-8'))
    files = []
    counts = dict(strings=0, context_reviewed=0, pending=0, tag_errors=0)
    dependency_cache = {}
    selected_files = 0
    for path in sorted((root / 'translated').rglob('*.msbt.json')):
        relative = path.relative_to(root / 'translated').as_posix()
        if scope and relative != scope and not relative.startswith(scope.rstrip('/') + '/'):
            continue
        _, _, sources, translations = review.pair(root, relative)
        selected_files += 1
        pending = []
        for label, entry in sources.items():
            src, dst = entry['src'], translations[label].get('dst', '')
            counts['strings'] += 1
            reasons = []
            try:
                review.check_tags(src, dst)
            except ValueError:
                reasons.append('tag_error')
                counts['tag_errors'] += 1
            record = ledger.get(relative + ':' + label, {})
            valid = (current_approval(record, src, dst, contract_hash) and
                     review.context_dependencies_current(root, record, dependency_cache))
            # A ledger record cannot waive a technical error.
            if valid and not reasons:
                counts['context_reviewed'] += 1
                continue
            counts['pending'] += 1
            if src and not dst:
                reasons.append('empty_translation')
            elif src and src == dst:
                reasons.append('unchanged_from_source')
            if any(phrase.casefold() in dst.casefold() for phrase in review.SUSPECTS):
                reasons.append('suspect_phrase')
            if '\x00' in dst:
                reasons.append('nul_character')
            pending.append({'label': label, 'reasons': reasons})
        if pending:
            weights = dict(tag_error=10000, nul_character=10000, suspect_phrase=100,
                           empty_translation=100, unchanged_from_source=1)
            score = sum(weights[reason] for x in pending for reason in x['reasons'])
            files.append({'file': relative, 'pending': pending, 'risk_score': score})
    if not selected_files:
        raise ValueError('No files found in requested scope')
    return contract_hash, counts, files


def make_plan(root, workers, batch_size, scope=''):
    contract_hash, counts, files = inventory(root, scope)
    # Every file belongs to one worker for the entire plan, even if it spans batches.
    loads = [0] * workers
    assignments = []
    for item in sorted(files, key=lambda x: (-x['risk_score'], -len(x['pending']), x['file'])):
        worker = min(range(workers), key=lambda n: (loads[n], n))
        loads[worker] += len(item['pending'])
        assignments.append(dict(item, worker=worker + 1))
    batches = []
    for item in assignments:
        # Preserve storage order; don't pretend label prefixes prove branch edges.
        for start in range(0, len(item['pending']), batch_size):
            rows = item['pending'][start:start + batch_size]
            batches.append({'id': f'b{len(batches)+1:06d}', 'worker': item['worker'],
                            'file': item['file'], 'items': rows})
    return {'schema': 1, 'kind': 'translation_batch_plan', 'contract_sha256': contract_hash,
            'scope': scope, 'counts_at_creation': counts, 'worker_loads': loads,
            'batches': batches,
            'rules': 'One worker owns each file. Work sequentially within a file. Export each batch '
                     'only when ready to review it. Reasons are candidates, not confirmed errors. '
                     'Identify speaker and listener from evidence; never infer solely from directory. '
                     'Storage adjacency and label prefix similarity are not verified dialogue links.'}


def load_plan(path):
    plan = review.read(path)
    if plan.get('schema') != 1 or plan.get('kind') != 'translation_batch_plan':
        raise ValueError('Unsupported batch plan')
    return plan


def export_batch(root, plan, batch_id, window, links=None):
    if plan['contract_sha256'] != review.digest((root / review.CONTRACT).read_text(encoding='utf-8')):
        raise ValueError('Contract changed; regenerate the plan')
    batch = next((b for b in plan['batches'] if b['id'] == batch_id), None)
    if not batch:
        raise ValueError('Unknown batch ID')
    # Re-evaluate approvals now so later exports do not re-review completed labels.
    contract_hash, _, files = inventory(root, batch['file'])
    pending = {x['label'] for f in files for x in f['pending']}
    labels = [x['label'] for x in batch['items'] if x['label'] in pending]
    if not labels:
        raise ValueError('Batch already reviewed; select another batch')
    # Empty-source records remain pending for explicit classification, not fabricated translations.
    _, _, sources, _ = review.pair(root, batch['file'])
    labels = [label for label in labels if sources[label]['src']]
    if not labels:
        raise ValueError('Batch contains only empty-source records; classify manually')
    packet = review.packet(root, batch['file'], labels, window)
    packet['batch'] = {'id': batch_id, 'worker': batch['worker'],
                       'reasons': {x['label']: x['reasons'] for x in batch['items'] if x['label'] in labels}}
    packet['context_files'] = {batch['file']: context_snapshot(root, batch['file'])}
    packet['linked_context'] = []
    # Explicit links must be supplied with evidence; no inferred graph is treated as real flow.
    if links:
        for link in links:
            if not isinstance(link.get('evidence'), str) or not link['evidence'].strip():
                raise ValueError('Context link requires evidence')
            _, _, linked_src, linked_dst = review.pair(root, link['file'])
            linked_labels = link['labels']
            if not linked_labels or len(set(linked_labels)) != len(linked_labels):
                raise ValueError('Context link requires unique nonempty labels')
            packet['linked_context'].append({'file': link['file'], 'evidence': link['evidence'],
                'entries': [{'label': k, 'src': linked_src[k]['src'], 'dst': linked_dst[k].get('dst', '')}
                            for k in linked_labels]})
            packet['context_files'][link['file']] = context_snapshot(root, link['file'])
    return packet


def validate_packet(root, packet, approval=True):
    if not packet.get('context_files') or packet['file'] not in packet['context_files']:
        raise ValueError('Missing context snapshots; export again')
    for relative, expected in packet['context_files'].items():
        if context_snapshot(root, relative) != expected:
            raise ValueError(f'Context changed; export and review again: {relative}')
    return review.validate(root, packet, require_approval=approval)


def status(root, plan):
    _, counts, files = inventory(root, plan.get('scope', ''))
    pending = {(f['file'], x['label']) for f in files for x in f['pending']}
    batches = []
    next_by_worker = {}
    for b in plan['batches']:
        n = sum((b['file'], x['label']) in pending for x in b['items'])
        batches.append({'id': b['id'], 'worker': b['worker'], 'pending': n,
                        'total': len(b['items'])})
        if n and b['worker'] not in next_by_worker:
            next_by_worker[b['worker']] = dict(id=b['id'], file=b['file'], pending=n)
    planned = {(b['file'], x['label']) for b in plan['batches'] for x in b['items']}
    return {'counts': counts, 'contract_changed': plan['contract_sha256'] !=
            review.digest((root / review.CONTRACT).read_text(encoding='utf-8')),
            'pending_outside_plan': len(pending - planned), 'batches': batches,
            'next_by_worker': next_by_worker,
            'note': 'Ledger coverage is recorded review evidence, not independent semantic acceptance.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=review.ROOT)
    commands = parser.add_subparsers(dest='command', required=True)
    plan = commands.add_parser('plan')
    plan.add_argument('--workers', type=int, default=4)
    plan.add_argument('--batch-size', type=int, default=20)
    plan.add_argument('--scope', default='')
    plan.add_argument('--out', type=Path, required=True)
    export = commands.add_parser('export')
    export.add_argument('--plan', type=Path, required=True)
    export.add_argument('--batch', required=True)
    export.add_argument('--window', type=int, choices=range(1, 11), default=3)
    export.add_argument('--links', type=Path, help='JSON list of {file, labels, evidence}')
    export.add_argument('--out', type=Path, required=True)
    report = commands.add_parser('status')
    report.add_argument('--plan', type=Path, required=True)
    report.add_argument('--out', type=Path, required=True)
    for name in ('validate', 'apply'):
        cmd = commands.add_parser(name)
        cmd.add_argument('packet', type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    if args.command == 'plan':
        if args.workers < 1 or args.batch_size < 1:
            raise ValueError('workers and batch-size must be positive')
        result = make_plan(root, args.workers, args.batch_size, args.scope)
    elif args.command == 'export':
        result = export_batch(root, load_plan(args.plan), args.batch, args.window,
                              review.read(args.links) if args.links else None)
    elif args.command == 'status':
        result = status(root, load_plan(args.plan))
    else:
        packet = review.read(args.packet)
        validate_packet(root, packet)
        if args.command == 'apply':
            # Reuse existing exact-label approval, tag and ledger gates.
            subprocess.run([sys.executable, '-B', str(Path(review.__file__).resolve()),
                            '--root', str(root), 'apply', str(args.packet.resolve())], check=True)
        print(f'{args.command}: {len(packet["entries"])} context-bound labels passed')
        return
    if args.out.exists():
        raise ValueError('Output exists; choose a new path to preserve prior run evidence')
    review.write(args.out, result)
    print(json.dumps({'output': str(args.out), 'counts': result.get('counts', result.get('counts_at_creation')),
                      'batches': len(result.get('batches', [])),
                      'next_by_worker': result.get('next_by_worker')}, ensure_ascii=False))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, subprocess.CalledProcessError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)
