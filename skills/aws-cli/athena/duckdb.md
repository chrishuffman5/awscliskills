# Athena DuckDB with AWS CLI v2

Athena introduced DuckDB in preview on December 1, 2026. [AWS CLI 2.43.1](https://github.com/aws/aws-cli/blob/2.43.1/CHANGELOG.rst)
added the query override and Arrow result stream. Check `aws --version` and
`aws athena start-query-execution help` for `--engine-version`.

## Run one DuckDB query

Check `aws athena list-engine-versions` in the target Region. Use the exact returned name.
For a single override choose an enabled engine 3 workgroup with a configured results location
or managed results. The first use can require permission to create a service-linked role.
Check `aws athena get-work-group --work-group "$WG"` for enforced settings, IAM Identity Center,
S3 Access Grants and capacity reservations, which can prevent the override. Keep governance
settings intact and use an eligible workgroup. A workgroup already using DuckDB needs no override.

```bash
QUERY_ID=$(aws athena start-query-execution \
  --query-string 'SELECT 1 AS answer' \
  --work-group "$WG" \
  --engine-version DuckDB --query QueryExecutionId --output text)
```

The request's engine override is named **EngineVersion** and the selected value is `DuckDB`; this is distinct from a workgroup's persistent `EngineVersion.SelectedEngineVersion` setting. AWS documents a DuckDB workgroup as the recommended setup, while the per-query override also allows an engine 3 workgroup to run an individual DuckDB query. A Spark workgroup cannot use this override. See [engine override requirements and limitations](https://docs.aws.amazon.com/athena/latest/ug/duckdb-engine-override.html) and [workgroup setup](https://docs.aws.amazon.com/athena/latest/ug/duckdb-workgroups.html).

Poll get-query-execution with a bounded timeout while queued or running. Check the effective engine. On failure or cancellation inspect the status reason. Only fetch rows after success.

```bash
aws athena get-query-execution --query-execution-id "$QUERY_ID" \
  --query 'QueryExecution.[Status.State,EngineVersion.EffectiveEngineVersion,Status.StateChangeReason]'

aws athena get-query-results --query-execution-id "$QUERY_ID"
```

For managed results, Athena retains results for 24 hours and `GetQueryResults` returns values as strings. For applications that can decode Apache Arrow IPC, the service also offers `GetQueryResultStream`; in 2.44.5 use `aws athena get-query-result-stream --query-execution-id "$QUERY_ID" results.arrow`. The last argument is a positional binary output path. That stream operation is separate from the ordinary `get-query-results` command. See [DuckDB result handling](https://docs.aws.amazon.com/athena/latest/ug/duckdb-query-results.html) and [read query results](https://docs.aws.amazon.com/athena/latest/ug/duckdb-query-results-read.html).

To retain result files longer or read them directly from S3, configure the DuckDB workgroup with a customer-managed results bucket. In that case, use `GetQueryResults` or read the S3 objects; `GetQueryResultStream` is not supported for customer-managed bucket results. See [result storage choices](https://docs.aws.amazon.com/athena/latest/ug/duckdb-query-results-storage.html).

Important constraints: DuckDB does not support query result reuse; engine override is not supported for Spark workgroups or workgroups with capacity reservation assignment. For query override on an engine 3 workgroup, incompatible `EngineConfiguration` settings can also reject the request. See [override limitations](https://docs.aws.amazon.com/athena/latest/ug/duckdb-engine-override.html).

## Manage a dedicated workgroup

Check that `DuckDB` is offered in the target Region, then choose a new name in `WG`.
This example uses managed results. Do not combine them with an S3 output location.

```bash
aws athena create-work-group --name "$WG" --configuration '{"EngineVersion":{"SelectedEngineVersion":"DuckDB"},"ManagedQueryResultsConfiguration":{"Enabled":true}}'
aws athena get-work-group --work-group "$WG" --query 'WorkGroup.Configuration.EngineVersion'
aws athena update-work-group --work-group "$WG" --description "DuckDB test queries"
aws athena get-work-group --work-group "$WG" --query 'WorkGroup.[State,Description]'
```

For cleanup, verify that no users, saved queries or running jobs still depend on the group.
Use `aws athena delete-work-group --work-group "$WG"` for an empty test group.
If the service rejects deletion, inspect dependencies before considering recursive deletion.
