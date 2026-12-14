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
        body = event.get("body") or "{}"
        if isinstance(body, str):
            body = json.loads(body)

        record_id = body.get("id")
        if not record_id:
            return response(400, {"message": "Record id is required"})

        updates = {k: v for k, v in body.items() if k != "id"}
        if not updates:
            return response(400, {"message": "Provide at least one field to update"})

        names = {}
        values = {}
        expressions = []
        for index, (key, value) in enumerate(updates.items()):
            name_key = f"#field{index}"
            value_key = f":value{index}"
            names[name_key] = key
            values[value_key] = value
            expressions.append(f"{name_key} = {value_key}")

        result = table.update_item(
            Key={"id": record_id},
            UpdateExpression="SET " + ", ".join(expressions),
            ExpressionAttributeNames=names,
            ExpressionAttributeValues=values,
            ConditionExpression="attribute_exists(id)",
            ReturnValues="ALL_NEW"
        )
        return response(200, {
            "message": "Record updated successfully",
            "record": result.get("Attributes", {})
        })
    except json.JSONDecodeError:
        return response(400, {"message": "Invalid JSON body"})
    except Exception as exc:
        print(f"Update error: {exc}")
        return response(500, {"message": "Could not update record"})
