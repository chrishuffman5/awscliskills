"""Validate the bundled snapshot and exercise representative lookups offline."""
import json
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'skills/aws-cli'
catalog = (root / 'catalog.md').read_text(encoding='utf8')
files = sorted((root / 'models').glob('*.json'))
assert {f.name for f in files} == set(re.findall(r'models/([\w-]+\.json)', catalog))
operations = 0
for file in files:
    data = json.loads(file.read_text(encoding='utf8'))
    shapes = data['shapes']
    for shape in shapes.values():
        refs = list(shape.get('members', {}).values())
        refs.extend(shape[key] for key in ('member', 'key', 'value') if key in shape)
        assert all(ref in shapes for ref in refs), (file, refs)
    for name, (options, output) in data['commands'].items():
        assert name and all(isinstance(required, bool) for _, required in options.values())
        operations += 1


def lookup(*args):
    return subprocess.check_output([sys.executable, str(root / 'scripts/lookup.py'), *args],
                                   text=True, cwd=root.parent)


assert 'start-query-execution +--engine-version' in lookup('athena', '--recent')
assert 'outfile*' in lookup('athena', 'get-query-result-stream')
assert '+ create-agent-context' in lookup('context', '--recent', '--find', 'agent-context')
assert 'ontologyId*' in lookup('context', '--shape', 'ConnectionMappingList', '--depth', '4')
assert 'RUNNING|PAUSED' in lookup('lambda', 'stop-durable-executions-by-function')
assert '--instance-ids' in lookup('ec2', 'wait', 'instance-running')
assert '--upload-id' in lookup('s3', 'presign')
assert 'aws amplifygen3 app create' in lookup('amplifygen3', 'app', 'create')
print(f'Checked {len(files)} catalog entries and {operations} command paths.')
