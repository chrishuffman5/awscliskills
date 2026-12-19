# Recent changes in Logs, OpenSearch, RDS and Lambda

These examples cover changes between [2.42.0 and 2.44.5](https://github.com/aws/aws-cli/compare/2.42.0...2.44.5).

## CloudWatch Logs

[put-subscription-filter](https://docs.aws.amazon.com/cli/latest/reference/logs/put-subscription-filter.html)
adds `--otlp-destination file://destination.json`. The structure includes authentication
and endpoint settings. Inspect the current filter with `describe-subscription-filters`
before replacing it. Keep authentication material out of the command line and repository.

## OpenSearch

Use [create-ingestion-job](https://docs.aws.amazon.com/cli/latest/reference/opensearch/create-ingestion-job.html)
for a bounded S3 ingestion and `create-ingestion-stream` for ongoing ingestion.
Inspect the source structure with `aws opensearch create-ingestion-job --generate-cli-skeleton input`.
Supply `--domain-name`, `--ingestion-job-name`, `--index-name` and `--source file://source.json`.
Track with `get-ingestion-job`. Jobs support cancellation and streams support deletion.

## RDS: restore under a different KMS key

Snapshot and point-in-time restore operations add `--kms-key-id`, so an eligible restored instance can use a new encryption key independent of the source snapshot's key:

```bash
aws rds restore-db-instance-from-db-snapshot \
  --db-instance-identifier restored-db --db-snapshot-identifier prod-snapshot \
  --kms-key-id arn:aws:kms:REGION:ACCOUNT:key/KEY-ID
```

The same parameter is available on `restore-db-instance-to-point-in-time`. Confirm key permissions and source snapshot encryption constraints before restore. The broader RDS model also adds backup retention period and preferred backup window on restore requests, and exposes backup settings when describing snapshots/automated backups. Source: [RDS CLI reference](https://docs.aws.amazon.com/cli/latest/reference/rds/).

## Lambda durable executions

[stop-durable-executions-by-function](https://docs.aws.amazon.com/cli/latest/reference/lambda/stop-durable-executions-by-function.html)
requires a status selection. Preview the intended scope before authorizing a bulk stop.

```bash
aws lambda stop-durable-executions-by-function --function-name "$FUNCTION" --execution-statuses RUNNING --dry-run
aws lambda list-durable-execution-jobs --function-name "$FUNCTION"
```

Use `PAUSED` only if paused executions belong in scope. For a submitted job,
use `get-durable-execution-job --function-name "$FUNCTION" --job-id "$JOB_ID"`.
Cancelling the job does not restart executions already stopped.
