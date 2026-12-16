
import json
import os
import uuid
import boto3

from decimal import Decimal

dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table(os.environ["TABLE_NAME"])


def response(status_code, body):
    return {
        "statusCode": status_code,
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    try:

        body = json.loads(event.get("body") or "{}")

        name = body.get("name")
        price_cents = body.get("priceCents")
        stock = body.get("stock")

        if (
            not isinstance(name, str)
            or not name.strip()
            or type(price_cents) is not int
            or price_cents <= 0
            or type(stock) is not int
            or stock < 0
        ):
            return response(
                400,
                {"message": "Invalid coffee details"}
            )

        coffee = {
            "coffeeId": str(uuid.uuid4()),
            "name": name.strip(),
            "priceCents": price_cents,
            "stock": stock
        }

        table.put_item(
            Item=coffee,
            ConditionExpression=
                "attribute_not_exists(coffeeId)"
        )

        return response(201, coffee)

    except Exception as error:

        print(f"Create coffee error: {error}")

        return response(
            500,
            {"message": "Unable to create coffee"}
        )
