#!/usr/bin/env python3
"""CSV exchange for AI editing; merge stages validated review packets by default."""
import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys

import translation_review as review
import translation_batches as batches

FIELDS = ['file', 'label', 'source_archive', 'source', 'current', 'neighbors',
          'proposal', 'status', 'reviewer', 'speaker', 'listener', 'situation',
          'context_evidence', 'notes']
EDITABLE = ['proposal', 'reviewer', 'speaker', 'listener', 'situation',
            'context_evidence', 'notes']


def csv_rows(path):
    csv.field_size_limit(16 * 1024 * 1024)
    with path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise ValueError(f'CSV headers must match exactly: {path}')
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f'Malformed CSV row at {path}:{reader.line_num}')
            yield row


def open_writer(path):
    handle = path.open('x', encoding='utf-8-sig', newline='')
    writer = csv.DictWriter(handle, fieldnames=FIELDS)
    writer.writeheader()
    return handle, writer


def neighbors(sources, translations, ordered, position, window):
    return [{'label': key, 'src': sources[key]['src'],
             'dst': translations[key].get('dst', '')}
            for key in ordered[max(0, position-window):position+window+1]
            if key != ordered[position]]


def export(root, out, scope='', window=1):
    if out.exists():
        raise ValueError('Output directory exists; choose a new snapshot directory')
    paths = sorted((root / 'translated').rglob('*.msbt.json'))
    paths = [p for p in paths if not scope or
             p.relative_to(root / 'translated').as_posix() == scope or
             p.relative_to(root / 'translated').as_posix().startswith(scope.rstrip('/') + '/')]
    if not paths:
        raise ValueError('No files in scope')
    out.mkdir(parents=True)
    contract = (root / review.CONTRACT).read_text(encoding='utf-8')
    manifest = {'schema': 1, 'kind': 'translation_csv', 'window': window,
                'contract_sha256': review.digest(contract), 'files': {}, 'rows': 0}
    handle, writer = open_writer(out / 'all.csv')
    try:
        for path in paths:
            relative = path.relative_to(root / 'translated').as_posix()
            source, _, sources, translations = review.pair(root, relative)
            manifest['files'][relative] = batches.context_snapshot(root, relative)
            ordered = list(sources)
            for position, label in enumerate(ordered):
                writer.writerow(dict(file=relative, label=label,
                    source_archive=source.get('archive', ''), source=sources[label]['src'],
                    current=translations[label].get('dst', ''),
                    neighbors=json.dumps(neighbors(sources, translations, ordered,
                                         position, window), ensure_ascii=False),
                    proposal='', status='draft', reviewer='', speaker='', listener='',
                    situation='', context_evidence='', notes=''))
                manifest['rows'] += 1
    finally:
        handle.close()
    review.write(out / 'manifest.json', manifest)
    (out / 'STYLE_CONTRACT.md').write_text(contract, encoding='utf-8')
    return {'output': str(out), 'rows': manifest['rows'], 'files': len(paths)}


def split(path, out, size):
    if out.exists():
        raise ValueError('Split output already exists')
    out.mkdir(parents=True)
    count = 0
    handle = None
    try:
        for row in csv_rows(path):
            if count % size == 0:
                if handle:
                    handle.close()
                handle, writer = open_writer(out / f'part-{count // size + 1:05d}.csv')
            writer.writerow(row)
            count += 1
    finally:
        if handle:
            handle.close()
    return {'rows': count, 'parts': (count + size - 1) // size}


def glyphs(text):
    return [c for c in text if 0xe000 <= ord(c) <= 0xf8ff or
            0xf0000 <= ord(c) <= 0xffffd or 0x100000 <= ord(c) <= 0x10fffd]


def merge(root, manifest_path, csv_paths, out, apply=False):
    manifest = review.read(manifest_path)
    if manifest.get('schema') != 1 or manifest.get('kind') != 'translation_csv':
        raise ValueError('Unsupported CSV manifest')
    if manifest['contract_sha256'] != review.digest((root / review.CONTRACT).read_text(encoding='utf-8')):
        raise ValueError('Style contract changed; export and review again')
    if out.exists():
        raise ValueError('Packet output exists; choose a new directory')
    selected, seen, skipped = {}, set(), 0
    for path in csv_paths:
        for row in csv_rows(path):
            key = row['file'], row['label']
            if key in seen:
                raise ValueError(f'Duplicate file/label: {key}')
            seen.add(key)
            if row['file'] not in manifest['files']:
                raise ValueError(f'Unknown file: {row["file"]}')
            if row['status'] not in ('draft', 'pending', 'approved'):
                raise ValueError(f'Unknown status for {key}: {row["status"]}')
            if row['status'] == 'approved':
                selected.setdefault(row['file'], []).append(row)
            else:
                skipped += 1
    if not selected:
        raise ValueError('No approved rows; fill proposal and review fields first')
    drafts = []
    # Validate every selected file BEFORE writing any packet or game translation.
    for relative, rows in sorted(selected.items()):
        if batches.context_snapshot(root, relative) != manifest['files'][relative]:
            raise ValueError(f'Stale source/translation/context: {relative}; export again')
        draft = review.packet(root, relative, [r['label'] for r in rows], manifest['window'])
        draft['context_files'] = {relative: manifest['files'][relative]}
        for item, row in zip(draft['entries'], rows):
            if (row['source'] != item['src'] or row['current'] != item['before'] or
                    row['source_archive'] != str(draft.get('source_archive_metadata') or '') or
                    json.loads(row['neighbors']) != item['neighbors']):
                raise ValueError(f'Immutable CSV columns changed: {relative}:{item["label"]}')
            if '\x00' in row['proposal']:
                raise ValueError(f'NUL in proposal: {relative}:{item["label"]}')
            if glyphs(row['source']) != glyphs(row['proposal']):
                raise ValueError(f'Ordered PUA glyphs differ: {relative}:{item["label"]}')
            item.update({k: row[k] for k in EDITABLE}, approved=True)
        review.validate(root, draft, require_approval=True)
        drafts.append(draft)
    out.mkdir(parents=True)
    packet_paths = []
    for draft in drafts:
        path = out / draft['file']
        review.write(path, draft)
        packet_paths.append(path)
    result = {'approved_rows': sum(len(d['entries']) for d in drafts),
              'changed_rows': sum(e['before'] != e['proposal'] for d in drafts for e in d['entries']),
              'skipped_rows': skipped, 'packets': len(drafts), 'applied': False}
    review.write(out / 'result.json', result)
    if apply:
        # The established apply command writes translations and the content-bound ledger.
        # Each packet owns a distinct file, so earlier writes cannot stale later packets.
        for path in packet_paths:
            subprocess.run([sys.executable, '-B', str(Path(review.__file__).resolve()),
                            '--root', str(root), 'apply', str(path.resolve())], check=True)
        result['applied'] = True
        review.write(out / 'result.json', result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=review.ROOT)
    sub = parser.add_subparsers(dest='command', required=True)
    exp = sub.add_parser('export')
    exp.add_argument('--out', type=Path, required=True)
    exp.add_argument('--scope', default='')
    exp.add_argument('--window', type=int, choices=range(0, 11), default=1)
    spl = sub.add_parser('split')
    spl.add_argument('csv', type=Path)
    spl.add_argument('--out', type=Path, required=True)
    spl.add_argument('--size', type=int, default=100)
    imp = sub.add_parser('merge')
    imp.add_argument('--manifest', type=Path, required=True)
    imp.add_argument('--csv', type=Path, action='append', required=True)
    imp.add_argument('--out', type=Path, required=True)
    imp.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.command == 'export':
        result = export(args.root.resolve(), args.out, args.scope, args.window)
    elif args.command == 'split':
        if args.size < 1:
            raise ValueError('Split size must be positive')
        result = split(args.csv, args.out, args.size)
    else:
        result = merge(args.root.resolve(), args.manifest, args.csv, args.out, args.apply)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, subprocess.CalledProcessError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)
