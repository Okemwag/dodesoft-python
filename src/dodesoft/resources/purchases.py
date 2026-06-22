from __future__ import annotations

from .._internal.http import AsyncTransport, SyncTransport
from ..models.purchase import (
    CaptureRequest,
    ChargeRequest,
    CreatePurchaseRequest,
    MarkAsPaidRequest,
    Payment,
    Purchase,
    RefundRequest,
)


class PurchasesResource:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def create(self, request: CreatePurchaseRequest) -> Purchase:
        resp = self._t.post("/purchases/", json=request.model_dump(exclude_none=True))
        return Purchase.model_validate(resp.json())

    def get(self, id: str) -> Purchase:
        resp = self._t.get(f"/purchases/{id}/")
        return Purchase.model_validate(resp.json())

    def cancel(self, id: str) -> Purchase:
        resp = self._t.post(f"/purchases/{id}/cancel/")
        return Purchase.model_validate(resp.json())

    def capture(self, id: str, request: CaptureRequest | None = None) -> Purchase:
        body = (request or CaptureRequest()).model_dump(exclude_none=True)
        resp = self._t.post(f"/purchases/{id}/capture/", json=body)
        return Purchase.model_validate(resp.json())

    def release(self, id: str) -> Purchase:
        resp = self._t.post(f"/purchases/{id}/release/")
        return Purchase.model_validate(resp.json())

    def charge(self, id: str, request: ChargeRequest) -> Purchase:
        resp = self._t.post(f"/purchases/{id}/charge/", json=request.model_dump())
        return Purchase.model_validate(resp.json())

    def delete_recurring_token(self, id: str) -> Purchase:
        resp = self._t.post(f"/purchases/{id}/delete_recurring_token/")
        return Purchase.model_validate(resp.json())

    def refund(self, id: str, request: RefundRequest | None = None) -> Payment:
        """
        Initiates a full or partial refund. Set request.amount in minor units for partial refunds.
        Check purchase.refund_availability and purchase.refundable_amount before calling.
        """
        body = (request or RefundRequest()).model_dump(exclude_none=True)
        resp = self._t.post(f"/purchases/{id}/refund/", json=body)
        return Payment.model_validate(resp.json())

    def mark_as_paid(self, id: str, request: MarkAsPaidRequest) -> Purchase:
        """Admin/operational use only — do not call from automated checkout flows."""
        resp = self._t.post(f"/purchases/{id}/mark_as_paid/", json=request.model_dump())
        return Purchase.model_validate(resp.json())

    def resend_invoice(self, id: str) -> Purchase:
        resp = self._t.post(f"/purchases/{id}/resend_invoice/")
        return Purchase.model_validate(resp.json())


class AsyncPurchasesResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(self, request: CreatePurchaseRequest) -> Purchase:
        resp = await self._t.post("/purchases/", json=request.model_dump(exclude_none=True))
        return Purchase.model_validate(resp.json())

    async def get(self, id: str) -> Purchase:
        resp = await self._t.get(f"/purchases/{id}/")
        return Purchase.model_validate(resp.json())

    async def cancel(self, id: str) -> Purchase:
        resp = await self._t.post(f"/purchases/{id}/cancel/")
        return Purchase.model_validate(resp.json())

    async def capture(self, id: str, request: CaptureRequest | None = None) -> Purchase:
        body = (request or CaptureRequest()).model_dump(exclude_none=True)
        resp = await self._t.post(f"/purchases/{id}/capture/", json=body)
        return Purchase.model_validate(resp.json())

    async def release(self, id: str) -> Purchase:
        resp = await self._t.post(f"/purchases/{id}/release/")
        return Purchase.model_validate(resp.json())

    async def charge(self, id: str, request: ChargeRequest) -> Purchase:
        resp = await self._t.post(f"/purchases/{id}/charge/", json=request.model_dump())
        return Purchase.model_validate(resp.json())

    async def delete_recurring_token(self, id: str) -> Purchase:
        resp = await self._t.post(f"/purchases/{id}/delete_recurring_token/")
        return Purchase.model_validate(resp.json())

    async def refund(self, id: str, request: RefundRequest | None = None) -> Payment:
        body = (request or RefundRequest()).model_dump(exclude_none=True)
        resp = await self._t.post(f"/purchases/{id}/refund/", json=body)
        return Payment.model_validate(resp.json())

    async def mark_as_paid(self, id: str, request: MarkAsPaidRequest) -> Purchase:
        resp = await self._t.post(f"/purchases/{id}/mark_as_paid/", json=request.model_dump())
        return Purchase.model_validate(resp.json())

    async def resend_invoice(self, id: str) -> Purchase:
        resp = await self._t.post(f"/purchases/{id}/resend_invoice/")
        return Purchase.model_validate(resp.json())
