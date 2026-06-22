from __future__ import annotations

from typing import Any

from .._internal.http import AsyncTransport, SyncTransport


class BillingResource:
    """
    Access to /billing/ and /billing_templates/ endpoints.

    POST /billing/ body shape is not documented in the OpenAPI schema.
    Pass a dict matching the DodeSoft billing payload.
    """

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def create_invoices(self, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.post("/billing/", json=req)
        return resp.json()

    def create_template(self, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.post("/billing_templates/", json=req)
        return resp.json()

    def list_templates(self) -> list[dict[str, Any]]:
        resp = self._t.get("/billing_templates/")
        return resp.json()

    def get_template(self, id: str) -> dict[str, Any]:
        resp = self._t.get(f"/billing_templates/{id}/")
        return resp.json()

    def update_template(self, id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.put(f"/billing_templates/{id}/", json=req)
        return resp.json()

    def delete_template(self, id: str) -> None:
        self._t.delete(f"/billing_templates/{id}/")

    def send_invoice(self, template_id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.post(f"/billing_templates/{template_id}/send_invoice/", json=req)
        return resp.json()

    def add_subscriber(self, template_id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.post(f"/billing_templates/{template_id}/add_subscriber/", json=req)
        return resp.json()

    def list_subscribers(self, template_id: str) -> list[dict[str, Any]]:
        resp = self._t.get(f"/billing_templates/{template_id}/clients/")
        return resp.json()

    def get_subscriber(self, template_id: str, client_id: str) -> dict[str, Any]:
        resp = self._t.get(f"/billing_templates/{template_id}/clients/{client_id}/")
        return resp.json()

    def update_subscriber(self, template_id: str, client_id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.patch(f"/billing_templates/{template_id}/clients/{client_id}/", json=req)
        return resp.json()


class AsyncBillingResource:
    """Async counterpart to BillingResource."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create_invoices(self, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.post("/billing/", json=req)
        return resp.json()

    async def create_template(self, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.post("/billing_templates/", json=req)
        return resp.json()

    async def list_templates(self) -> list[dict[str, Any]]:
        resp = await self._t.get("/billing_templates/")
        return resp.json()

    async def get_template(self, id: str) -> dict[str, Any]:
        resp = await self._t.get(f"/billing_templates/{id}/")
        return resp.json()

    async def update_template(self, id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.put(f"/billing_templates/{id}/", json=req)
        return resp.json()

    async def delete_template(self, id: str) -> None:
        await self._t.delete(f"/billing_templates/{id}/")

    async def send_invoice(self, template_id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.post(f"/billing_templates/{template_id}/send_invoice/", json=req)
        return resp.json()

    async def add_subscriber(self, template_id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.post(f"/billing_templates/{template_id}/add_subscriber/", json=req)
        return resp.json()

    async def list_subscribers(self, template_id: str) -> list[dict[str, Any]]:
        resp = await self._t.get(f"/billing_templates/{template_id}/clients/")
        return resp.json()

    async def get_subscriber(self, template_id: str, client_id: str) -> dict[str, Any]:
        resp = await self._t.get(f"/billing_templates/{template_id}/clients/{client_id}/")
        return resp.json()

    async def update_subscriber(self, template_id: str, client_id: str, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.patch(f"/billing_templates/{template_id}/clients/{client_id}/", json=req)
        return resp.json()
