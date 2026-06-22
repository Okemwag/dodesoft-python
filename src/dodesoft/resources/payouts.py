from __future__ import annotations

from .._internal.http import AsyncTransport, SyncTransport
from ..models.common import PaymentMethodsResponse
from ..models.payout import CreatePayoutRequest, Payout


class PayoutsResource:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def list_methods(self, brand_id: str, currency: str, language: str | None = None) -> PaymentMethodsResponse:
        params: dict = {"brand_id": brand_id, "currency": currency}
        if language:
            params["language"] = language
        resp = self._t.get("/payout_methods/", params=params)
        return PaymentMethodsResponse.model_validate(resp.json())

    def create(self, request: CreatePayoutRequest) -> Payout:
        resp = self._t.post("/payouts/", json=request.model_dump(exclude_none=True))
        return Payout.model_validate(resp.json())

    def get(self, id: str) -> Payout:
        resp = self._t.get(f"/payouts/{id}/")
        return Payout.model_validate(resp.json())


class AsyncPayoutsResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def list_methods(self, brand_id: str, currency: str, language: str | None = None) -> PaymentMethodsResponse:
        params: dict = {"brand_id": brand_id, "currency": currency}
        if language:
            params["language"] = language
        resp = await self._t.get("/payout_methods/", params=params)
        return PaymentMethodsResponse.model_validate(resp.json())

    async def create(self, request: CreatePayoutRequest) -> Payout:
        resp = await self._t.post("/payouts/", json=request.model_dump(exclude_none=True))
        return Payout.model_validate(resp.json())

    async def get(self, id: str) -> Payout:
        resp = await self._t.get(f"/payouts/{id}/")
        return Payout.model_validate(resp.json())
