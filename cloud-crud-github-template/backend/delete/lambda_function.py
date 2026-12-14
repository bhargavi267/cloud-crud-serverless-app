import json
import os
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

def response(status_code, payload):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "OPTIONS,GET,POST,PUT,DELETE"
        },
        "body": json.dumps(payload, default=str)
    }

def lambda_handler(event, context):
    try:
        params = event.get("queryStringParameters") or {}
        record_id = params.get("id")

        if not record_id:
            body = event.get("body") or "{}"
            if isinstance(body, str):
                body = json.loads(body)
            record_id = body.get("id")

        if not record_id:
            return response(400, {"message": "Record id is required"})

        table.delete_item(
            Key={"id": record_id},
            ConditionExpression="attribute_exists(id)"
        )
        return response(200, {"message": "Record deleted successfully"})
    except json.JSONDecodeError:
        return response(400, {"message": "Invalid JSON body"})
    except Exception as exc:
        print(f"Delete error: {exc}")
        return response(500, {"message": "Could not delete record"})
