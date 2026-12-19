# S3 and VPC Lattice changes since AWS CLI 2.42.0

## Multipart upload links

[aws s3 presign](https://docs.aws.amazon.com/cli/latest/reference/s3/presign.html)
now accepts `--upload-id` and `--part-number` together. Use the ID from an active
multipart upload and the correct bucket and key. Treat the resulting URL as a secret.

```bash
aws s3 presign "s3://$BUCKET/$KEY" --upload-id "$UPLOAD_ID" --part-number 1 --expires-in 900
```

The link retrieves a single part via HTTP GET. See the [2.44.5 command implementation](https://github.com/aws/aws-cli/blob/2.44.5/awscli/customizations/s3/subcommands.py) for the paired flags.

## S3 Vectors and S3 Tables

- Read `aws s3vectors get-vector-bucket-logging --vector-bucket-name "$NAME"` before
  changing access logging. [put-vector-bucket-logging](https://docs.aws.amazon.com/cli/latest/reference/s3vectors/put-vector-bucket-logging.html)
  accepts `--vector-bucket-logging-status file://logging.json`. Under `loggingEnabled`,
  supply `targetBucket`, `targetPrefix` and `targetObjectKeyFormat`. Verify destination permissions.
- For [S3 Tables replication](https://docs.aws.amazon.com/cli/latest/reference/s3tables/put-table-replication.html),
  each destination now accepts `metrics.status`. Preserve other destinations when submitting
  a revised configuration and read it back with `get-table-replication` or `get-table-bucket-replication`.

## VPC Lattice

[update-service](https://docs.aws.amazon.com/cli/latest/reference/vpc-lattice/update-service.html)
and `create-service` now expose a maximum request duration of 60 to 1800 seconds.
The idle timeout is separate. Record the old value before a change and read it back afterward.

```bash
aws vpc-lattice get-service --service-identifier "$ID" --query maxRequestDurationSeconds
aws vpc-lattice update-service --service-identifier "$ID" --max-request-duration-seconds 300
aws vpc-lattice get-service --service-identifier "$ID" --query maxRequestDurationSeconds
```
