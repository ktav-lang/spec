"""Структурные проверки дополнительных регрессий API 0.9."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / 'versions/0.9/regressions'
COUNTS = {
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
    for raw, tagged in data['wire']['leaves']:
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
