# AWS resource configuration

Recorded resource names:

- Region: `us-east-1`
- API Gateway API: `cloud-crud-api`
- Stage: `prod`
- API resource: `/records`
- Lambda functions: `cloud-crud-ui`, `cloud-crud-create`, `cloud-crud-read`, `cloud-crud-update`, `cloud-crud-delete`
- DynamoDB table: `cloudcrudrecords`
- DynamoDB partition key: `id` (String)
- S3 bucket: confirm exact bucket name in the AWS console before documenting it publicly.
- IAM policies/roles recorded: `CloudCRUDTableAccess`, `CloudCRUDS3Access`

## Suggested per-function DynamoDB permissions

Scope each statement to the ARN of `cloudcrudrecords` in your account.

- Create: `dynamodb:PutItem`
- Read: `dynamodb:Scan`, and `dynamodb:GetItem` only if the handler uses it
- Update: `dynamodb:UpdateItem`
- Delete: `dynamodb:DeleteItem`

Do not attach `AmazonDynamoDBFullAccess` merely for convenience. Add only the actions and resources actually needed.
