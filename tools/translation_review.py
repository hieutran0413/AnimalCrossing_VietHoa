#!/usr/bin/env python3
"""Context packets, reviewed exact-label edits, and content-bound coverage. No network."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import os

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = Path('docs/design/TRANSLATION_STYLE_CONTRACT.md')
TAG = re.compile(r'\{TAG:[^}]*\}')
SUSPECTS = ('giải nén', 'bắt kịp', 'trả phòng', 'dưới thời tiết',
            'một miếng bánh', 'nhóc cậu', 'anh cậu', 'người bạn của tôi')


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent,
                                     delete=False) as handle:
        temp = Path(handle.name)
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def index(data):
    result = {}
    for entry in data['entries']:
        label = entry['label']
        if not isinstance(label, str) or label in result:
            raise ValueError(f'Duplicate/invalid label: {label!r}')
        result[label] = entry
    return result


def glyphs(text):
    return [c for c in text if 0xe000 <= ord(c) <= 0xf8ff or
            0xf0000 <= ord(c) <= 0xffffd or 0x100000 <= ord(c) <= 0x10fffd]


def check_tags(src, dst):
    if not isinstance(src, str) or not isinstance(dst, str):
        raise ValueError('Text must be a string')
    if '\x00' in dst:
        raise ValueError('NUL character in text')
    for text in (src, dst):
        tags = TAG.findall(text)
        if text.count('{TAG:') != len(tags):
            raise ValueError('Unclosed tag')
        for tag in tags:
            payload = tag[5:-1]
            if not payload or len(payload) % 2 or any(c not in '0123456789abcdefABCDEF' for c in payload):
                raise ValueError(f'Invalid hex tag: {tag}')
    if TAG.findall(src) != TAG.findall(dst):
        raise ValueError('Ordered tags differ from source')
    if glyphs(src) != glyphs(dst):
        raise ValueError('Ordered PUA glyphs differ from source')


def translated_path(root, relative):
    path = (root / 'translated' / relative).resolve()
    if not path.is_relative_to((root / 'translated').resolve()) or not path.name.endswith('.msbt.json'):
        raise ValueError(f'Invalid translation path: {relative}')
    return path


def pair(root, relative):
    target = translated_path(root, relative)
    raw = root / 'raw' / relative
    source, current = read(raw), read(target)
    sources, translations = index(source), index(current)
    if set(sources) != set(translations):
        raise ValueError(f'Source/translation labels differ: {relative}')
    return source, current, sources, translations


def context_dependencies_current(root, record, cache=None):
    """New batch reviews also expire when the context actually read changes."""
    cache = {} if cache is None else cache
    for dependency in record.get('context_dependencies', []):
        relative = dependency['file']
        if relative not in cache:
            _, _, sources, translations = pair(root, relative)
            cache[relative] = (sources, translations)
        sources, translations = cache[relative]
        label = dependency['label']
        if label not in sources or label not in translations:
            return False
        if (dependency['src_sha256'] != digest(sources[label]['src']) or
                dependency['dst_sha256'] != digest(translations[label].get('dst', ''))):
            return False
    return True


def packet(root, relative, labels, window):
    source, current, sources, translations = pair(root, relative)
    ordered = list(sources)
    unknown = set(labels) - sources.keys()
    if unknown:
        raise ValueError(f'Unknown labels: {sorted(unknown)}')
    items = []
    for label in labels:
        position = ordered.index(label)
        src = sources[label]['src']
        if not src:
            raise ValueError(f'Missing source: {label}')
        items.append({'label': label, 'src': src, 'before': translations[label].get('dst', ''),
                      'proposal': '', 'reviewer': '', 'speaker': '', 'listener': '',
                      'situation': '', 'context_evidence': '', 'notes': '', 'approved': False,
                      'neighbors': [{'label': other, 'src': sources[other]['src'],
                                     'dst': translations[other].get('dst', '')}
                                    for other in ordered[max(0, position-window):position+window+1]
                                    if other != label]})
    contract = (root / CONTRACT).read_text(encoding='utf-8')
    return {'schema': 1, 'file': relative, 'source_archive_metadata': source.get('archive'),
            'contract_sha256': digest(contract), 'contract': contract,
            'instructions': 'Translate by meaning and persona. Preserve exact ordered tags. '
            'Neighbors are storage adjacency, NOT proven dialogue flow. Identify speaker/listener '
            'and cite context evidence before approval. Idiom examples are not fixed replacements. '
            'Source metadata may differ from target region: verify against target binary before release.',
            'entries': items}


def validate(root, draft, require_approval=False):
    if draft.get('schema') != 1:
        raise ValueError('Unsupported packet schema')
    if draft['contract_sha256'] != digest((root / CONTRACT).read_text(encoding='utf-8')):
        raise ValueError('Style contract changed; prepare/review again')
    _, current, sources, translations = pair(root, draft['file'])
    for relative, expected in draft.get('context_files', {}).items():
        _, _, context_src, context_dst = pair(root, relative)
        rows = [(label, row['src'], context_dst[label].get('dst', ''))
                for label, row in context_src.items()]
        if digest(json.dumps(rows, ensure_ascii=False)) != expected:
            raise ValueError(f'Context changed; export and review again: {relative}')
    seen = set()
    if not draft['entries']:
        raise ValueError('Empty draft')
    for item in draft['entries']:
        label = item['label']
        if label in seen or label not in sources:
            raise ValueError(f'Duplicate/unknown draft label: {label}')
        seen.add(label)
        if item['src'] != sources[label]['src'] or item['before'] != translations[label].get('dst', ''):
            raise ValueError(f'Stale source or translation: {label}')
        if not isinstance(item['proposal'], str) or not item['proposal'].strip():
            raise ValueError(f'Empty proposal: {label}')
        try:
            check_tags(item['src'], item['proposal'])
        except ValueError as error:
            raise ValueError(f'{label}: {error}') from error
        if require_approval:
            required = ('reviewer', 'speaker', 'listener', 'situation', 'context_evidence')
            if item.get('approved') is not True or any(not isinstance(item.get(key), str) or not item[key].strip() for key in required):
                raise ValueError(f'Missing approval/context evidence: {label}')
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    sub = parser.add_subparsers(dest='command', required=True)
    prepare = sub.add_parser('prepare', help='Export source, neighbors, contract and review fields')
    prepare.add_argument('--file', required=True, help='Path relative to translated/')
    prepare.add_argument('--label', action='append', required=True)
    prepare.add_argument('--window', type=int, default=2, choices=range(0, 11))
    prepare.add_argument('--out', type=Path, required=True)
    for name in ('validate', 'apply'):
        cmd = sub.add_parser(name)
        cmd.add_argument('draft', type=Path)
    coverage = sub.add_parser('coverage', help='Count current content-bound context approvals')
    coverage.add_argument('--out', type=Path, required=True)
    scan = sub.add_parser('scan', help='Mine suspects only; never classify as confirmed errors')
    scan.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    ledger_path = root / 'docs/quality/translation_review_ledger.json'
    if args.command == 'prepare':
        if args.out.exists():
            raise ValueError('Output exists; choose a new packet path')
        write(args.out, packet(root, args.file, args.label, args.window))
    elif args.command in ('validate', 'apply'):
        draft = read(args.draft)
        current = validate(root, draft, require_approval=args.command == 'apply')
        if args.command == 'apply':
            ledger = read(ledger_path) if ledger_path.exists() else {}
            _, _, sources, _ = pair(root, draft['file'])
            translations = index(current)
            for item in draft['entries']:
                translations[item['label']]['dst'] = item['proposal']
            for item in draft['entries']:
                ledger[draft['file'] + ':' + item['label']] = {
                    key: item[key] for key in ('reviewer', 'speaker', 'listener', 'situation', 'context_evidence', 'notes')}
                ledger[draft['file'] + ':' + item['label']].update(
                    src_sha256=digest(item['src']), dst_sha256=digest(item['proposal']),
                    contract_sha256=draft['contract_sha256'], status='context_reviewed')
                if draft.get('context_files'):
                    dependencies = {(draft['file'], n['label']) for n in item['neighbors']}
                    for link in draft.get('linked_context', []):
                        dependencies.update((link['file'], n['label']) for n in link['entries'])
                    records = []
                    for relative, label in sorted(dependencies):
                        if relative == draft['file']:
                            dep_src, dep_dst = sources[label]['src'], translations[label].get('dst', '')
                        else:
                            _, _, dep_sources, dep_translations = pair(root, relative)
                            dep_src, dep_dst = dep_sources[label]['src'], dep_translations[label].get('dst', '')
                        records.append(dict(file=relative, label=label,
                                            src_sha256=digest(dep_src), dst_sha256=digest(dep_dst)))
                    ledger[draft['file'] + ':' + item['label']]['context_dependencies'] = records
            # Translation first: a failed ledger write cannot create false coverage.
            write(translated_path(root, draft['file']), current)
            write(ledger_path, ledger)
        print(f"{args.command}: {len(draft['entries'])} exact labels passed")
    else:
        ledger = read(ledger_path) if ledger_path.exists() else {}
        contract_hash = digest((root / CONTRACT).read_text(encoding='utf-8'))
        counts = {'files': 0, 'strings': 0, 'context_reviewed': 0, 'not_currently_reviewed': 0}
        candidates = []
        dependency_cache = {}
        for path in sorted((root / 'translated').rglob('*.msbt.json')):
            relative = path.relative_to(root / 'translated').as_posix()
            _, _, sources, translations = pair(root, relative)
            counts['files'] += 1
            for label, entry in translations.items():
                counts['strings'] += 1
                src, dst = sources[label]['src'], entry.get('dst', '')
                record = ledger.get(relative + ':' + label, {})
                valid = (record.get('status') == 'context_reviewed' and
                         record.get('src_sha256') == digest(src) and
                         record.get('dst_sha256') == digest(dst) and
                         record.get('contract_sha256') == contract_hash and
                         context_dependencies_current(root, record, dependency_cache))
                counts['context_reviewed' if valid else 'not_currently_reviewed'] += 1
                if args.command == 'scan':
                    hits = [phrase for phrase in SUSPECTS if phrase.casefold() in dst.casefold()]
                    if hits:
                        candidates.append({'file': relative, 'label': label, 'src': src,
                                           'dst': dst, 'suspects': hits, 'status': 'needs_context_review'})
        write(args.out, {'counts': counts, 'candidates': candidates} if args.command == 'scan' else counts)
        print(json.dumps(counts, ensure_ascii=False))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)
