from __future__ import annotations

from .._internal.http import AsyncTransport, SyncTransport
from ..models.common import PaymentMethodsResponse


class PaymentMethodsResource:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def list(
        self,
        brand_id: str,
        currency: str,
        country: str | None = None,
        recurring: bool | None = None,
        skip_capture: bool | None = None,
        preauthorization: bool | None = None,
        language: str | None = None,
    ) -> PaymentMethodsResponse:
        params: dict = {"brand_id": brand_id, "currency": currency}
        if country:
            params["country"] = country
        if recurring is not None:
            params["recurring"] = str(recurring).lower()
        if skip_capture is not None:
            params["skip_capture"] = str(skip_capture).lower()
        if preauthorization is not None:
            params["preauthorization"] = str(preauthorization).lower()
        if language:
            params["language"] = language
        resp = self._t.get("/payment_methods/", params=params)
        return PaymentMethodsResponse.model_validate(resp.json())


class AsyncPaymentMethodsResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def list(self, brand_id: str, currency: str, **kwargs) -> PaymentMethodsResponse:
        params: dict = {"brand_id": brand_id, "currency": currency, **kwargs}
        resp = await self._t.get("/payment_methods/", params=params)
        return PaymentMethodsResponse.model_validate(resp.json())
