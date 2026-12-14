# Cloud CRUD – Serverless Cloud Management Application

A serverless CRUD application deployed on Amazon Web Services. The project exposes record-management operations through Amazon API Gateway, runs the backend with AWS Lambda, and stores records in Amazon DynamoDB. An Amazon S3 bucket was also created as part of the project setup.

> **Repository note:** This repository template documents the deployed AWS architecture and provides clean, reproducible Lambda handler examples. The original source code entered directly in the AWS console was not available for export during preparation, so these handlers are reference implementations—not a claim that they are byte-for-byte copies of the deployed functions. Replace them with your exact deployed source if you have it.

## Architecture

```text
Browser
   |
   v
Amazon API Gateway (cloud-crud-api)
   |  /records
   |  POST / GET / PUT / DELETE
   v
AWS Lambda
   |-- cloud-crud-create
   |-- cloud-crud-read
   |-- cloud-crud-update
   `-- cloud-crud-delete
   |
   v
Amazon DynamoDB (cloudcrudrecords)
   Partition key: id (String)

Amazon S3 bucket: cloud-crud-user-files-529115901728
```

## AWS resources used

| Resource | Name / configuration |
|---|---|
| Region | `us-east-1` |
| API Gateway | `cloud-crud-api` |
| API stage | `prod` |
| API resource | `/records` |
| HTTP methods | `POST`, `GET`, `PUT`, `DELETE` |
| Lambda – create | `cloud-crud-create` |
| Lambda – read | `cloud-crud-read` |
| Lambda – update | `cloud-crud-update` |
| Lambda – delete | `cloud-crud-delete` |
| Lambda – UI | `cloud-crud-ui` |
| DynamoDB table | `cloudcrudrecords` |
| DynamoDB partition key | `id` (String) |
| S3 bucket | `cloud-crud-user-files-529115901728` (verify exact name in your AWS console) |

## API endpoint

The deployed invoke URL recorded for this project is:

`https://29r0w1nvrc.execute-api.us-east-1.amazonaws.com/prod`

The records endpoint is:

`https://29r0w1nvrc.execute-api.us-east-1.amazonaws.com/prod/records`

| Method | Endpoint | Operation |
|---|---|---|
| POST | `/records` | Create a record |
| GET | `/records` | Read records |
| PUT | `/records` | Update a record |
| DELETE | `/records` | Delete a record |

The deployment was tested in the API Gateway console. Recorded test results: POST `201`, GET `200`, PUT `200`, DELETE `200`.

## Repository structure

```text
cloud-crud-serverless-app/
├── README.md
├── .gitignore
├── frontend/
│   └── README.md
├── backend/
│   ├── create/lambda_function.py
│   ├── read/lambda_function.py
│   ├── update/lambda_function.py
│   └── delete/lambda_function.py
└── docs/
    ├── aws-resources.md
    └── deployment-notes.md
```

## Lambda configuration

For the reference handlers in this repository:

- Runtime: Python 3.x
- Handler: `lambda_function.lambda_handler`
- Environment variable: `TABLE_NAME=cloudcrudrecords`
- Execution role: allow only the required DynamoDB actions on the `cloudcrudrecords` table.
- Enable API Gateway invocation permission for each integrated Lambda.

Each handler folder is intended to be uploaded to its corresponding Lambda function. The AWS SDK for Python (`boto3`) is available in the standard Lambda Python runtime.

## Run / deploy

1. Create the DynamoDB table `cloudcrudrecords` with partition key `id` (String).
2. Create four Lambda functions using the names above.
3. Add `TABLE_NAME=cloudcrudrecords` to each function's environment variables.
4. Set the handler to `lambda_function.lambda_handler`.
5. Give each function the minimum DynamoDB permissions it needs.
6. Create or configure API Gateway routes under `/records` and connect each method to its matching Lambda.
7. Deploy the API to the `prod` stage.
8. Update the API URL in your frontend configuration.

## Security

- Never commit AWS access keys, secret keys, session tokens, or `.env` files.
- Do not publish account-specific credentials or private IAM policy data.
- Use least-privilege IAM permissions instead of broad administrator access.
- Review S3 bucket public-access settings before using the bucket for uploads.
- Consider enabling authentication and request validation before exposing the API publicly.

## Cleanup and cost

AWS resources may incur charges depending on configuration and usage. Delete resources only after confirming they are no longer needed. Check Lambda, API Gateway, DynamoDB, S3, and CloudWatch billing separately.

## Built with

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon S3
- AWS IAM
- Python (boto3)
- HTML, CSS and JavaScript (frontend)

## Author

**Sabbineedi Bhargavi**
