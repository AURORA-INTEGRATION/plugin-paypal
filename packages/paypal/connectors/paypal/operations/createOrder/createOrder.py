"""paypal connector — createOrder."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.paypal.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("paypal", input["paypal_alias"])
    body = {"intent": input.get("intent", "CAPTURE"), "purchase_units": input["purchase_units"]}
    return request(config, "POST", "v2/checkout/orders", json_body=body)
