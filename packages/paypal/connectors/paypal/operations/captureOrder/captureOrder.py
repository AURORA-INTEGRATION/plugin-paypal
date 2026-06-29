"""paypal connector — captureOrder."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.paypal.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("paypal", input["paypal_alias"])
    return request(config, "POST", f"v2/checkout/orders/{input['order_id']}/capture", json_body={})
