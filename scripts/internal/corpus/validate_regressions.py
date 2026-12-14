"""Структурные проверки дополнительных регрессий API 0.9."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / 'versions/0.9/regressions'
COUNTS = {
    'wire_order': 4,
    'combined': {'edits': 5, 'reject_loads': 3, 'duplicates': 2, 'leaves': 2, 'writer_errors': 2},
    'layout_wire': {'layout': 14, 'writer_errors': 4},
    'format_edit': {'comments': 5, 'indent': 4, 'bad_escape': 3, 'duplicates': 3},
    'edges': {'hash_keys': 5, 'insert': 2, 'text': None, 'trivia': 5,
              'wire_errors': 5, 'quoted': 3},
    'remove': 24, 'escapes': 8, 'strings': 8,
    'transitions': {'contexts': 10, 'values': 7},
    'edit': {'insert_true': 3, 'raw': 6, 'colon': 5, 'markers': 5, 'promotion': 4,
             'rename': 3, 'order': 2, 'widths': 3, 'compact': 4, 'closers': 23,
             'reopened': 4, 'multiline': 3},
    'wire': {'reject_loads': 1, 'reject_dumps': 2, 'depths': 4, 'leaves': 6},
    'typed': {'wrong_pair_size': 2, 'extra_entries': 2, 'batch': None, 'maps': None,
              'nested': None, 'bad_tuple': None, 'missing_field': None},
    'cli': {'help': 2, 'errors': 3, 'invalid_utf8': 1, 'malformed': None,
            'valid': None, 'formatted': None},
}


def check(name, value, shape):
    if isinstance(shape, dict):
        if not isinstance(value, dict) or value.keys() != shape.keys():
            raise ValueError(f'{name}: unexpected fields')
        for key, count in shape.items():
            check(f'{name}.{key}', value[key], count)
    elif shape is None:
        if not isinstance(value, str) or not value:
            raise ValueError(f'{name}: expected nonempty string')
    elif not isinstance(value, list) or len(value) != shape:
        raise ValueError(f'{name}: expected {shape} items')


if __name__ == '__main__':
    data = {path.stem: json.loads(path.read_text(encoding='utf-8')) for path in ROOT.glob('*.json')}
    check('regressions', data, COUNTS)
    for source, path, segments, expected in data['remove']:
        if not segments or not path or source == expected:
            raise ValueError(f'invalid removal: {source!r}')
    for source, escape, index in data['escapes']:
        if not escape.startswith('\\') or not 0 <= index < source.count(escape):
            raise ValueError(f'invalid escape location: {source!r}')
    for _, wire in data['transitions']['values']:
        json.loads(wire)
    for source, wire in data['wire_order']:
        obj = json.loads(wire)
        if not source or not isinstance(obj, dict) or len(obj) < 2 or json.dumps(
                obj, ensure_ascii=False, separators=(',', ':')) != wire:
            raise ValueError('invalid ordered wire pair')
    combined = data['combined']
    for source, path, value, expected in combined['edits']:
        if 'old' not in source or not path or not value or 'old' in expected or source == expected:
            raise ValueError('invalid combined edit')
    for source in combined['reject_loads']:
        if not any(tag in source for tag in ('$i', '$f', '$serde_json::private::Number')):
            raise ValueError('expected reserved key')
    for raw, tagged in data['wire']['leaves'] + combined['leaves']:
        json.loads(raw)
        json.loads(tagged)
    for group in ('hash_keys', 'insert'):
        for source, path, expected in data['edges'][group]:
            if '##' not in source or not path or source == expected:
                raise ValueError(f'invalid inline edit: {source!r}')
    for source, has_trivia in data['edges']['trivia']:
        if not source or not isinstance(has_trivia, bool):
            raise ValueError(f'invalid trivia case: {source!r}')
    for raw in data['edges']['wire_errors']:
        json.loads(raw)
    cases = data['format_edit']
    for source, expected in cases['comments']:
        if not source or not expected.endswith(chr(10)) or chr(13) in expected:
            raise ValueError('expected canonical line endings')
    for source, path, expected in cases['indent']:
        if not path or source == expected or 'k: true' not in expected:
            raise ValueError('invalid insertion')
    for source, escape in cases['bad_escape']:
        if escape != chr(92) + 'q' or source.count(escape) != 1:
            raise ValueError('invalid escape oracle')
    for raw in cases['duplicates'] + combined['duplicates']:
        duplicates = []
        def inspect_pairs(pairs):
            if len(dict(pairs)) != len(pairs):
                duplicates.append(pairs)
            return dict(pairs)
        json.loads(raw, object_pairs_hook=inspect_pairs)
        if not duplicates:
            raise ValueError('expected duplicate JSON keys')
    for source, value, expected in data['layout_wire']['layout']:
        if 'old' not in source or value[0] not in '[{' or not expected.startswith('cfg: {'):
            raise ValueError('invalid layout vector')
    for raw, reason, path in data['layout_wire']['writer_errors'] + combined['writer_errors']:
        node = json.loads(raw)
        for key in path:
            while isinstance(node, list):
                node = node[0]
            node = node[key]
        if not ((reason == 'EmptyKeyName' and path[-1] == '') or
                (reason == 'CRByte' and isinstance(node, str) and chr(13) in node)):
            raise ValueError('invalid writer rejection')
