# Refresh the CLI catalog

Use trusted [AWS CLI source tags](https://github.com/aws/aws-cli/tags) 2.32.34, 2.42.0 and 2.44.5.
For each tag use an isolated Python environment with the dependencies listed in that checkout's
pyproject.toml and the checkout root on PYTHONPATH. The export uses private CLI interfaces.
Disable instance metadata and point AWS_CONFIG_FILE and AWS_SHARED_CREDENTIALS_FILE at
empty files to avoid local overrides. No AWS account is required.

Run `python tools/export_cli.py OUTPUT` once per tag from the repository root with the
same absolute output directory outside the repository. Confirm all three version directories
were created. Then run `python tools/build_catalog.py OUTPUT` with Python 3.10+.
Use fresh output directories for new builds and review removed groups for stale files.
Run `python tools/check_catalog.py` to check references and representative queries.
When moving the comparison window, update version labels, reference links, counts and examples.

The builder excludes internal cli-dev, hidden arguments and empty legacy service stubs.
It keeps four standalone utilities as help entries. It compares leaf command paths, visible
operation arguments, structure members, required members and enums. It does not compare
every constraint or prose description. Check new examples against the tagged CLI and current
service guides. For this snapshot the expected count is 463 entries and 21,239 leaf paths.

Model facts are derived from the [AWS CLI](https://github.com/aws/aws-cli/tree/2.44.5),
copyright Amazon.com, Inc. or its affiliates, under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
The generated files omit documentation and reorganize the command tables and type information.
