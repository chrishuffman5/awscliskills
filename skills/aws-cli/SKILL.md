---
name: aws-cli
description: >-
  Use AWS CLI v2 to discover, create, inspect, modify, troubleshoot, and delete
  AWS resources. Look up commands, required options, nested input and output
  fields, waiters, and recent changes across services.
---

# AWS CLI v2 reference

1. Resolve the exact command group in the [2.44.5 catalog](catalog.md). For a known
   group, go directly to `python scripts/lookup.py GROUP --find RESOURCE` from this
   skill directory. Run it again with the operation name for flags and nested types.
   The helper reads bundled data offline. Without Python, search `models/GROUP.json`.
2. Use [service-index.md](service-index.md) for the 190 curated guides. Read the
   relevant guide and command file when available. A guide may combine multiple
   groups or document an older service. Prefer the catalog for current spellings
   and the installed CLI's help for what can run locally. For example, CodeDeploy
   uses `deploy`, EventBridge uses `events`, MSK uses `kafka`, Lex V2 uses
   `lexv2-models` and `lexv2-runtime`, and S3 has both `s3` and `s3api`.
3. Follow [resource lifecycle and validation](lifecycle.md) for changes, including
   dependencies, asynchronous completion, replacement semantics and cleanup.
   Check `aws --version` and `aws GROUP OPERATION help` before relying on new flags.
   If the client predates a feature, describe the version gap and upgrade path.
   Check regional availability and preview enrollment independently.

For recent changes use `--recent` (since 2.42.0) or `--changes` (since 2.32.34).
See [Athena DuckDB](athena/duckdb.md), [AWS Context](lifecycle.md#aws-context-example),
[Logs, OpenSearch, RDS and Lambda](recent-g-r.md), and [S3 and VPC Lattice](recent-s-z.md).

## General CLI Conventions

### Output Formats

```bash
--output json    # Default. Full JSON response.
--output text    # Tab-delimited. Good for scripting with awk/cut.
--output table   # Human-readable table.
--output yaml    # YAML format.
```

### Filtering with --query (JMESPath)

```bash
# Single field
aws ecs describe-clusters --query 'clusters[0].clusterArn'

# Multiple fields
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,State.Name]'

# Filter by value
aws ecs list-services --query 'serviceArns[?contains(@,`my-service`)]'

# Flatten nested arrays
aws ec2 describe-instances --query 'Reservations[].Instances[].InstanceId'
```

### Pagination

```bash
--no-paginate          # Disable automatic pagination (get first page only)
--max-items N          # Limit total items returned
--page-size N          # Items per API call (controls request size, not total)
--starting-token TOK   # Resume from previous NextToken
```

Most `list-*` and `describe-*` commands paginate automatically in CLI v2.

### Waiters

Wait for a resource to reach a specific state. Format: `aws <service> wait <waiter-name>`.

```bash
aws ecs wait services-stable --cluster my-cluster --services my-service
aws ecs wait tasks-running --cluster my-cluster --tasks arn:aws:ecs:...
aws ecs wait tasks-stopped --cluster my-cluster --tasks arn:aws:ecs:...
aws ec2 wait instance-running --instance-ids i-1234567890abcdef0
aws ec2 wait instance-terminated --instance-ids i-1234567890abcdef0
aws ec2 wait vpc-available --vpc-ids vpc-123
aws ec2 wait subnet-available --subnet-ids subnet-123
aws ec2 wait nat-gateway-available --nat-gateway-ids nat-123
```

Waiters poll at intervals and timeout after a set number of attempts. Use `--cli-read-timeout` and `--cli-connect-timeout` to adjust.

### Common Global Options

```bash
--region REGION        # Override default region
--profile PROFILE      # Use named profile from ~/.aws/config
--no-cli-pager         # Disable pager (useful in scripts)
--cli-input-json       # Read input from JSON file: --cli-input-json file://input.json
--cli-input-yaml       # Read input from YAML file
--generate-cli-skeleton # Output input skeleton (for building --cli-input-json files)
--debug                # Full debug logging
--dry-run              # Supported by some EC2 commands — validates without executing
```

### JSON Input Files

For commands with complex input, use `--cli-input-json`:

```bash
# Generate skeleton
aws ecs register-task-definition --generate-cli-skeleton output > task-def.json

# Edit the skeleton, then use it
aws ecs register-task-definition --cli-input-json file://task-def.json
```

### Error Handling in Scripts

```bash
# Check exit code
if aws ecs describe-clusters --clusters my-cluster --query 'clusters[0].status' --output text | grep -q ACTIVE; then
  echo "Cluster is active"
fi

# Capture errors
result=$(aws ecs create-service --cli-input-json file://service.json 2>&1) || {
  echo "Failed: $result"
  exit 1
}
```

### ARN Format

```
arn:aws:<service>:<region>:<account-id>:<resource-type>/<resource-name>
```

Examples:
- `arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster`
- `arn:aws:ecs:us-east-1:123456789012:service/my-cluster/my-service`
- `arn:aws:ecs:us-east-1:123456789012:task-definition/my-task:1`
- `arn:aws:ecr:us-east-1:123456789012:repository/my-repo`

### Environment Variables

```bash
AWS_DEFAULT_REGION       # Default region
AWS_ACCESS_KEY_ID        # Access key
AWS_SECRET_ACCESS_KEY    # Secret key
AWS_SESSION_TOKEN        # Session token (temporary credentials)
AWS_PROFILE              # Named profile
AWS_DEFAULT_OUTPUT       # Default output format
```
