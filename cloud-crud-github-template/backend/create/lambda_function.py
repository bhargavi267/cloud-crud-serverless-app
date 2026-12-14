import json
import os
import uuid
import boto3
from decimal import Decimal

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
        body = event.get("body") or "{}"
        if isinstance(body, str):
            body = json.loads(body)

        if not isinstance(body, dict) or not body:
            return response(400, {"message": "Request body must contain record data"})

        record = dict(body)
        record.setdefault("id", str(uuid.uuid4()))

        table.put_item(
            Item=record,
            ConditionExpression="attribute_not_exists(id)"
        )
        return response(201, {"message": "Record created successfully", "record": record})

    except json.JSONDecodeError:
        return response(400, {"message": "Invalid JSON body"})
    except Exception as exc:
        print(f"Create error: {exc}")
        return response(500, {"message": "Could not create record"})
