"""Read the bundled AWS CLI snapshot. Requires Python 3.9+, no AWS access."""
import argparse
import json
from pathlib import Path

MODELS = Path(__file__).resolve().parents[1] / 'models'


def describe(shapes, name, depth, seen=()):
    if name not in shapes:
        return name or 'see command help'
    shape = shapes[name]
    kind = shape['type']
    if name in seen or depth < 0:
        return '@' + name

    def child(key):
        return describe(shapes, key, depth - 1, seen + (name,))

    if 'members' in shape:
        required = shape.get('required', [])
        fields = [k + ('*' if k in required else '') + ': ' + child(v)
                  for k, v in shape['members'].items()]
        kind = ('one of ' if shape.get('union') else '') + '{' + ', '.join(fields) + '}'
    elif kind == 'list':
        kind = '[' + child(shape['member']) + ']'
    elif kind == 'map':
        kind = 'map(' + child(shape['key']) + ' -> ' + child(shape['value']) + ')'
    if 'enum' in shape:
        kind += ' ' + '|'.join(shape['enum'])
    for key in ('min', 'max', 'sensitive', 'streaming', 'eventstream'):
        if key in shape:
            kind += f' {key}={shape[key]}'
    return kind


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('group')
    parser.add_argument('operation', nargs='*', help='exact operation, including wait NAME')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--changes', action='store_true', help='since 2.32.34')
    mode.add_argument('--recent', action='store_true', help='since 2.42.0')
    mode.add_argument('--shape', help='inspect a named shape')
    parser.add_argument('--find', default='', help='substring in command names or changes')
    parser.add_argument('--depth', type=int, choices=range(5), default=1)
    args = parser.parse_args()
    if args.group not in {p.stem for p in MODELS.glob('*.json')}:
        parser.error('Unknown group. Search catalog.md for the product name.')
    data = json.loads((MODELS / (args.group + '.json')).read_text(encoding='utf8'))
    commands, shapes = data['commands'], data['shapes']
    op = ' '.join(args.operation)
    if args.shape:
        if args.shape not in shapes:
            parser.error('Unknown shape. Custom arguments may only be documented in CLI help.')
        print(describe(shapes, args.shape, args.depth))
    elif args.changes or args.recent:
        lines = data['recent' if args.recent else 'changes']
        term = (args.find or op).lower()
        if lines and lines[0].startswith('New group.'):
            baseline = '2.42.0' if args.recent else '2.32.34'
            print(f'New group since {baseline} in the 2.44.5 snapshot.')
            lines = ['+ ' + name for name in commands] or ['+ ' + args.group]
        print('\n'.join(x for x in lines if term in x.lower()) or 'No matching changes.')
    elif not commands:
        print(f'Standalone command. See aws {args.group} help')
    elif not op:
        matches = [x for x in commands if args.find.lower() in x.lower()]
        if not matches:
            parser.error('No matching commands. Try a shorter resource name.')
        print('\n'.join(matches))
    elif op in commands:
        options, output = commands[op]
        print(f'aws {args.group} {op}   (* required, @ use --shape)')
        for key, (name, required) in options.items():
            print(key + ('*' if required else ''), describe(shapes, name, args.depth))
        if output:
            print('Output:', describe(shapes, output, args.depth))
        print('https://docs.aws.amazon.com/cli/latest/reference/' + args.group + '/'
              + op.replace(' ', '/') + '.html')
    else:
        parser.error('Unknown operation. List commands with --find RESOURCE.')


if __name__ == '__main__':
    main()
