"""Shared client for the `paypal` connector (Orders v2, OAuth2 client credentials)."""
from __future__ import annotations

from typing import Any

import httpx


def _base(config: dict[str, Any]) -> str:
    return ("https://api-m.sandbox.paypal.com" if config.get("environment") == "sandbox"
            else "https://api-m.paypal.com")


def _token(config: dict[str, Any]) -> str:
    with httpx.Client(timeout=30) as client:
        resp = client.post(f"{_base(config)}/v1/oauth2/token",
                          data={"grant_type": "client_credentials"},
                          auth=(config.get("client_id", ""), config.get("client_secret", "")))
    resp.raise_for_status()
    return resp.json()["access_token"]


def request(config: dict[str, Any], method: str, path: str,
            json_body: dict | None = None) -> dict[str, Any]:
    url = f"{_base(config)}/{path.lstrip('/')}"
    headers = {"Authorization": f"Bearer {_token(config)}", "Content-Type": "application/json"}
    with httpx.Client(timeout=30) as client:
        resp = client.request(method.upper(), url, headers=headers, json=json_body)
    try:
        body = resp.json() if resp.content else None
    except ValueError:
        body = resp.text
    return {"status_code": resp.status_code, "body": body}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    try:
        _token(config)
        return {"ok": True}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}
