from __future__ import annotations

from .._internal.http import AsyncTransport, SyncTransport
from ..models.common import PublicKeyResponse
from ..models.webhook import (
    CreateWebhookRequest,
    PatchWebhookRequest,
    Webhook,
    WebhookDelivery,
    WebhookPayload,
)
from ..signature import verify_signature_or_raise


class WebhooksResource:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def create(self, request: CreateWebhookRequest) -> Webhook:
        resp = self._t.post("/webhooks/", json=request.model_dump(exclude_none=True))
        return Webhook.model_validate(resp.json())

    def list(self) -> list[Webhook]:
        resp = self._t.get("/webhooks/")
        return [Webhook.model_validate(w) for w in resp.json()]

    def get(self, id: str) -> Webhook:
        resp = self._t.get(f"/webhooks/{id}/")
        return Webhook.model_validate(resp.json())

    def update(self, id: str, request: CreateWebhookRequest) -> Webhook:
        resp = self._t.put(f"/webhooks/{id}/", json=request.model_dump(exclude_none=True))
        return Webhook.model_validate(resp.json())

    def patch(self, id: str, request: PatchWebhookRequest) -> Webhook:
        resp = self._t.patch(f"/webhooks/{id}/", json=request.model_dump(exclude_none=True))
        return Webhook.model_validate(resp.json())

    def delete(self, id: str) -> None:
        self._t.delete(f"/webhooks/{id}/")

    def deliveries(self, id: str, source_type: str) -> list[WebhookDelivery]:
        resp = self._t.get("/webhooks/deliveries/", params={"id": id, "source_type": source_type})
        return [WebhookDelivery.model_validate(d) for d in resp.json()]

    def get_public_key(self) -> PublicKeyResponse:
        resp = self._t.get("/public_key/")
        return PublicKeyResponse.model_validate(resp.json())

    def parse_verified(self, raw_body: bytes, signature_b64: str, public_key_pem: str) -> WebhookPayload:
        """Verifies X-Signature and returns a parsed WebhookPayload. Raises on failure."""
        verify_signature_or_raise(raw_body, signature_b64, public_key_pem)
        return WebhookPayload.model_validate_json(raw_body)


class AsyncWebhooksResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(self, request: CreateWebhookRequest) -> Webhook:
        resp = await self._t.post("/webhooks/", json=request.model_dump(exclude_none=True))
        return Webhook.model_validate(resp.json())

    async def list(self) -> list[Webhook]:
        resp = await self._t.get("/webhooks/")
        return [Webhook.model_validate(w) for w in resp.json()]

    async def get(self, id: str) -> Webhook:
        resp = await self._t.get(f"/webhooks/{id}/")
        return Webhook.model_validate(resp.json())

    async def get_public_key(self) -> PublicKeyResponse:
        resp = await self._t.get("/public_key/")
        return PublicKeyResponse.model_validate(resp.json())

    def parse_verified(self, raw_body: bytes, signature_b64: str, public_key_pem: str) -> WebhookPayload:
        verify_signature_or_raise(raw_body, signature_b64, public_key_pem)
        return WebhookPayload.model_validate_json(raw_body)
