from __future__ import annotations

import os

import httpx

from ._internal.http import AsyncTransport, SyncTransport
from .resources.account import AccountResource, AsyncAccountResource
from .resources.billing import AsyncBillingResource, BillingResource
from .resources.clients import AsyncClientsResource, ClientsResource
from .resources.payment_methods import AsyncPaymentMethodsResource, PaymentMethodsResource
from .resources.payouts import AsyncPayoutsResource, PayoutsResource
from .resources.purchases import AsyncPurchasesResource, PurchasesResource
from .resources.webhooks import AsyncWebhooksResource, WebhooksResource

_DEFAULT_BASE_URL = "https://gate.dodesoft.com/api/v1"


class DodeSoft:
    """
    Synchronous DodeSoft API client.

    Usage::

        client = DodeSoft(api_key=os.environ["DODESOFT_API_KEY"])
        purchase = client.purchases.create(CreatePurchaseRequest(...))
        client.close()

    Or as a context manager::

        with DodeSoft(api_key="...") as client:
            purchase = client.purchases.create(...)
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        resolved_key = api_key or os.environ.get("DODESOFT_API_KEY", "")
        resolved_url = base_url or os.environ.get("DODESOFT_BASE_URL", _DEFAULT_BASE_URL)

        self._transport = SyncTransport(resolved_key, resolved_url, http_client)

        self.purchases = PurchasesResource(self._transport)
        self.payment_methods = PaymentMethodsResource(self._transport)
        self.payouts = PayoutsResource(self._transport)
        self.webhooks = WebhooksResource(self._transport)
        self.clients = ClientsResource(self._transport)
        self.billing = BillingResource(self._transport)
        self.account = AccountResource(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> DodeSoft:
        return self

    def __exit__(self, *_) -> None:
        self.close()


class AsyncDodeSoft:
    """
    Asynchronous DodeSoft API client.

    Usage::

        async with AsyncDodeSoft(api_key=os.environ["DODESOFT_API_KEY"]) as client:
            purchase = await client.purchases.create(CreatePurchaseRequest(...))
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        resolved_key = api_key or os.environ.get("DODESOFT_API_KEY", "")
        resolved_url = base_url or os.environ.get("DODESOFT_BASE_URL", _DEFAULT_BASE_URL)

        self._transport = AsyncTransport(resolved_key, resolved_url, http_client)

        self.purchases = AsyncPurchasesResource(self._transport)
        self.payment_methods = AsyncPaymentMethodsResource(self._transport)
        self.payouts = AsyncPayoutsResource(self._transport)
        self.webhooks = AsyncWebhooksResource(self._transport)
        self.clients = AsyncClientsResource(self._transport)
        self.billing = AsyncBillingResource(self._transport)
        self.account = AsyncAccountResource(self._transport)

    async def aclose(self) -> None:
        await self._transport.aclose()

    async def __aenter__(self) -> AsyncDodeSoft:
        return self

    async def __aexit__(self, *_) -> None:
        await self.aclose()
