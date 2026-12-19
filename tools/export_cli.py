"""Run with the tagged aws-cli checkout and its dependencies on PYTHONPATH."""
import json
import sys
from pathlib import Path

import awscli
from awscli.clidriver import create_clidriver


def walk(group, prefix=''):
    for name, command in group.subcommand_table.items():
        if getattr(command, '_UNDOCUMENTED', False):
            continue
        if getattr(command, 'subcommand_table', None):
            yield from walk(command, prefix + name + ' ')
            continue
        yield prefix + name, command


def export(group):
    commands = {}
    for name, command in walk(group):
        options = {}
        for key, arg in getattr(command, 'arg_table', {}).items():
            if getattr(arg, '_UNDOCUMENTED', False) or key in ('cli-input-json', 'cli-input-yaml', 'generate-cli-skeleton'):
                continue
            model = getattr(arg, 'argument_model', None)
            options[arg.cli_name] = [getattr(model, 'name', None), bool(getattr(arg, 'required', False))]
        op = getattr(command, '_operation_model', None)
        output = getattr(op, 'output_shape', None)
        commands[name] = [options, getattr(output, 'name', None)]
    model = getattr(group, '_service_model', None)
    data = getattr(model, '_service_description', {})
    shapes = {}
    for name, shape in data.get('shapes', {}).items():
        clean = {k: shape[k] for k in ('type', 'enum', 'required', 'union', 'min', 'max',
                                        'sensitive', 'streaming', 'eventstream') if k in shape}
        if 'members' in shape:
            clean['members'] = {k: v['shape'] for k, v in shape['members'].items()}
        for key in ('member', 'key', 'value'):
            if key in shape:
                clean[key] = shape[key]['shape']
        shapes[name] = clean
    return dict(title=data.get('metadata', {}).get('serviceFullName'), commands=commands, shapes=shapes)


if __name__ == '__main__':
    dest = Path(sys.argv[1]) / awscli.__version__
    dest.mkdir(parents=True, exist_ok=True)
    for name, group in sorted(create_clidriver()._get_command_table().items()):
        if name == 'cli-dev' or getattr(group, '_UNDOCUMENTED', False):
            continue
        result = export(group)
        (dest / (name + '.json')).write_text(json.dumps(result), encoding='utf8')
