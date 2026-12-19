# Resource lifecycle and offline lookup

From this skill's directory, search the [catalog](catalog.md) by AWS product or command group.
The lookup helper uses Python 3.9+ and makes no network or credential calls.

```sh
python scripts/lookup.py context --find agent-context
python scripts/lookup.py context --recent --find agent-context
python scripts/lookup.py context create-agent-context --depth 2
python scripts/lookup.py context --shape ConnectionMapping
python scripts/lookup.py ec2 wait instance-running
python scripts/lookup.py athena --recent
python scripts/lookup.py rds --changes --find snapshot
```

An asterisk marks a required field. A bare argument such as `outfile` is positional.
Follow `@Name` with `--shape Name` to expand complex or recursive structures.
Keep nested field casing exact. A union takes one alternative. Pick one form of a
boolean flag. Omission can have a different effect from explicitly setting false.

Without Python, search `models/GROUP.json` for the operation. Each command maps to
an option dictionary and output shape. Option values are [shape name, required].
Look up names in `shapes`. The `changes` and `recent` sections compare against
2.32.34 and 2.42.0 respectively. Plus and minus mark additions and removals.
A tilde marks changed references or required flags. Shared shapes can affect multiple
commands and include output-only fields. Inspect the operation before sending a field.

The snapshot covers CLI command tables and selected model constraints. Global options,
input skeleton switches, custom parser details, defaults, service-side restrictions,
permissions, and prose-only updates require help or [AWS documentation](https://docs.aws.amazon.com/cli/latest/reference/).
A custom argument with a generic type such as InputShape or PageArgument needs CLI help.
For standalone commands use `aws GROUP help`. Check the [tagged changelog](https://github.com/aws/aws-cli/blob/2.44.5/CHANGELOG.rst)
for behavioral changes. A product can have separate control and runtime groups.

## Build and verify a change

1. Resolve account, partition, profile and Region. When executing, confirm identity
   with `aws sts get-caller-identity` using the same profile as the resource commands.
   Locate resources by exact ID or ARN. Paginate inventory and check for shared ownership.
2. Search by noun across commands. Creation can use create, run, register, put or import.
   Modification can use update, modify, associate, set or a replacement put. Deletion can
   use delete, terminate, deregister or disassociate. Some resources are immutable or
   managed by another service. Follow the documented operation and ownership model.
3. Inspect `aws GROUP OPERATION help`. Where supported, generate an input skeleton
   with `--generate-cli-skeleton input`. Remove unused placeholders and populate only
   intended fields. Use `--cli-input-json file://request.json` for a whole request or
   `--option file://value.json` for just that option. Validate supported operations
   offline with `--generate-cli-skeleton output` plus the proposed inputs. This does
   not check permissions, quotas, dependencies or regional availability. In 2.44.5
   generated output examples for Context create-agent-context and VPC Lattice
   update-service can fail validation on synthetic response fields. Check whether
   the failing field belongs to the request or response before modifying inputs.
4. For creation, check existing names, dependencies, service roles and cost. Reuse a
   client token only for retries of the same request. Save the returned identifier.
   For updates, read current state, preserve unrelated fields on replacement writes,
   use revision IDs where supported, and compare before and after. Avoid replaying
   read-only output fields as inputs.
5. Before deletion, confirm scope, dependents, retention and recovery options. Explain
   irreversible effects. Avoid force, cascade and snapshot suppression unless intended.
   Remove only authorized dependencies in reverse order. Check batch responses for
   individual failures even when the CLI exits successfully.
6. Use a matching waiter where available. Otherwise poll get/describe with backoff
   and a deadline. Stop on terminal failure and report the reason. On timeout, inspect
   state before retrying. After deletion distinguish documented absence from denied
   access. Never infer success from a missing result on the first page.

## AWS Context example

Use existing connection and ontology IDs in a local `mappings.json` file. Check their
access scope first. This example uses one [agent context](https://docs.aws.amazon.com/cli/latest/reference/context/create-agent-context.html).

```json
[{"connectionId":"CONNECTION_ID","ontologyMappings":[{"ontologyId":"ONTOLOGY_ID"}]}]
```

Create and inspect the returned ID. Wait for ACTIVE before modifying it.

```bash
ID=$(aws context create-agent-context --name example-context --connection-mappings file://mappings.json --query id --output text)
aws context get-agent-context --agent-context-id "$ID" --query '[id,status,connectionMappings]'
```

To change only the description, check that the ID is correct and verify the result after activation.

```bash
aws context update-agent-context --agent-context-id "$ID" --description "Sales reporting"
aws context get-agent-context --agent-context-id "$ID" --query '[status,description]'
```

For authorized teardown, check consumers and associations, then use
`aws context delete-agent-context --agent-context-id "$ID"`. Poll get until the service
reports the resource absent. Leave the shared connection and ontology intact.
