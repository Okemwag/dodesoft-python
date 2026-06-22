from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import Field

from .common import _Base, ClientDetails, PaymentDetails, Product, StatusEntry, TransactionData, RelatedObject


class PurchaseStatus(StrEnum):
    CREATED = "created"
    SENT = "sent"
    VIEWED = "viewed"
    ERROR = "error"
    CANCELLED = "cancelled"
    OVERDUE = "overdue"
    EXPIRED = "expired"
    HOLD = "hold"
    RELEASED = "released"
    PENDING_RELEASE = "pending_release"
    PENDING_CAPTURE = "pending_capture"
    PREAUTHORIZED = "preauthorized"
    PAID = "paid"
    PENDING_EXECUTE = "pending_execute"
    PENDING_CHARGE = "pending_charge"
    CHARGEBACK = "chargeback"
    PENDING_REFUND = "pending_refund"
    REFUNDED = "refunded"

    @property
    def is_final(self) -> bool:
        return self in {self.PAID, self.CANCELLED, self.EXPIRED, self.REFUNDED, self.RELEASED}

    @property
    def is_pending(self) -> bool:
        return self in {
            self.PENDING_EXECUTE, self.PENDING_CAPTURE,
            self.PENDING_RELEASE, self.PENDING_CHARGE, self.PENDING_REFUND,
        }


class RefundAvailability(StrEnum):
    ALL = "all"
    FULL_ONLY = "full_only"
    PARTIAL_ONLY = "partial_only"
    PIS_ALL = "pis_all"
    PIS_PARTIAL = "pis_partial"
    NONE = "none"


class PurchaseDetails(_Base):
    products: list[Product]
    currency: str | None = None
    total: int | None = None
    language: str | None = None
    notes: str | None = None
    metadata: dict[str, Any] | None = None
    single_attempt: bool = False


class Purchase(_Base):
    id: str
    type: str = ""
    created_on: int = 0
    updated_on: int = 0
    client: ClientDetails | None = None
    purchase: PurchaseDetails | None = None
    payment: PaymentDetails | None = None
    transaction_data: TransactionData | None = None
    status: PurchaseStatus = PurchaseStatus.CREATED
    status_history: list[StatusEntry] = Field(default_factory=list)
    brand_id: str = ""
    client_id: str | None = None
    billing_template_id: str | None = None
    reference: str = ""
    is_test: bool = False
    is_recurring_token: bool = False
    recurring_token: str | None = None
    skip_capture: bool = False
    force_recurring: bool = False
    send_receipt: bool = False
    marked_as_paid: bool = False
    refund_availability: RefundAvailability | None = None
    refundable_amount: int | None = None
    checkout_url: str = ""
    direct_post_url: str | None = None
    invoice_url: str | None = None
    success_redirect: str | None = None
    failure_redirect: str | None = None
    cancel_redirect: str | None = None
    success_callback: str | None = None


class Payment(_Base):
    id: str
    type: str = ""
    created_on: int = 0
    updated_on: int = 0
    client: ClientDetails | None = None
    payment: PaymentDetails | None = None
    transaction_data: TransactionData | None = None
    related_to: RelatedObject | None = None
    reference: str = ""
    is_test: bool = False
    brand_id: str = ""


# ─── Request models ──────────────────────────────────────────────────────────

class CreatePurchaseRequest(_Base):
    purchase: PurchaseDetails
    brand_id: str
    client: ClientDetails | None = None
    client_id: str | None = None
    reference: str | None = None
    success_redirect: str | None = None
    failure_redirect: str | None = None
    cancel_redirect: str | None = None
    success_callback: str | None = None
    send_receipt: bool = False
    skip_capture: bool = False
    is_recurring_token: bool = False
    force_recurring: bool = False
    payment_method_whitelist: list[str] | None = None


class CaptureRequest(_Base):
    amount: int | None = None


class ChargeRequest(_Base):
    recurring_token: str


class RefundRequest(_Base):
    amount: int | None = None
    reference: str | None = None


class MarkAsPaidRequest(_Base):
    paid_on: int
