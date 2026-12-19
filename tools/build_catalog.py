"""Build the offline catalog from three export_cli.py output directories."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills/aws-cli'
BASE, FALL, CURRENT = '2.32.34', '2.42.0', '2.44.5'
UTILITIES = {'login', 'logout', 'signup', 'update'}


def read(version):
    result = {}
    for file in sorted((Path(sys.argv[1]) / version).glob('*.json')):
        model = json.loads(file.read_text(encoding='utf8'))
        if model['commands'] or file.stem in UTILITIES:
            result[file.stem] = model
    return result


def differences(old, new):
    if old is None:
        return ['New group. List commands for its full surface.']
    lines = []
    for section in ('commands', 'shapes'):
        prev, curr = old[section], new[section]
        for name in sorted(curr.keys() | prev.keys()):
            if name not in prev or name not in curr:
                if section == 'commands':
                    lines.append(('+' if name in curr else '-') + ' ' + name)
                continue
            a, b = prev[name], curr[name]
            if a == b:
                continue
            if section == 'commands':
                a, b = a[0], b[0]
                label = name
            else:
                label = 'shape ' + name
                for field in ('enum', 'required'):
                    x, y = set(a.get(field, [])), set(b.get(field, []))
                    if x != y:
                        lines.append(label + ' ' + field + ' ' + delta(x, y))
                a, b = a.get('members', {}), b.get('members', {})
            changes = delta(a.keys(), b.keys())
            changed = ['~' + k for k in sorted(a.keys() & b.keys()) if a[k] != b[k]]
            if changes or changed:
                lines.append(' '.join([label, changes, *changed]).strip())
    return lines


def delta(x, y):
    return ' '.join(['+' + k for k in sorted(y - x)] + ['-' + k for k in sorted(x - y)])


def render(groups):
    return ', '.join(f'[`{k}`](models/{k}.json)' for k in sorted(groups)) or 'None'


def main():
    base, fall, current = map(read, (BASE, FALL, CURRENT))
    dest = ROOT / 'models'
    dest.mkdir(exist_ok=True)
    rows = []
    for key, data in current.items():
        data['changes'] = differences(base.get(key), data)
        data['recent'] = differences(fall.get(key), data)
        count = len(data['commands'])
        title = data['title'] or 'CLI utility'
        rows.append(f'| [`{key}`](models/{key}.json) | {title} | {count or "standalone"} | '
                    f'{len(data["changes"])} | {len(data["recent"])} |')
        with (dest / (key + '.json')).open('w', encoding='utf8', newline='\n') as out:
            out.write('{\n')
            for i, (field, value) in enumerate(data.items()):
                if i:
                    out.write(',\n')
                out.write(json.dumps(field) + ': ')
                if isinstance(value, dict):
                    out.write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(v, separators=(',', ':'))
                                                 for k, v in value.items()) + '\n}')
                else:
                    out.write(json.dumps(value, indent=1))
            out.write('\n}\n')
    intro = f"""# AWS CLI {CURRENT} command catalog

{len(current)} top-level entries, including CLI utilities. Search by command or product name.
Run `python scripts/lookup.py GROUP` from the skill directory, then add an operation or
`--changes` or `--recent`. See [usage and limitations](lifecycle.md).
Counts include leaf commands such as waiters. Change counts measure lines of differences,
not launches. A new group gets one marker. A zero can still hide documentation or runtime changes.

## Added since {FALL} (November 20, 2026)

{render(current.keys() - fall.keys())}

## Other additions since {BASE}

{render((current.keys() - base.keys()) & fall.keys())}

## No longer exposing commands from {BASE}

{', '.join(sorted(base.keys() - current.keys()))}. Verify migration paths before using old guides.

## All groups

| Group | AWS model name | Commands | Since {BASE} | Since {FALL} |
|---|---|---:|---:|---:|
"""
    (ROOT / 'catalog.md').write_text(intro + '\n'.join(rows) + '\n', encoding='utf8', newline='\n')
    for previous in (base, fall):
        print(len(previous), len(current), 'added', len(current.keys() - previous.keys()),
              'removed', len(previous.keys() - current.keys()))
        common = current.keys() & previous.keys()
        print('changed', sum(bool(differences(previous[k], current[k])) for k in common),
              'new operations in common groups', sum(len(current[k]['commands'].keys() -
                                                        previous[k]['commands'].keys()) for k in common))
    print('leaf commands', sum(len(d['commands']) for d in current.values()))


if __name__ == '__main__':
    main()
