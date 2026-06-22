from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import Field

from .common import _Base


class WebhookEvent(StrEnum):
    PURCHASE_CREATED = "purchase.created"
    PURCHASE_PAID = "purchase.paid"
    PURCHASE_PAYMENT_FAILURE = "purchase.payment_failure"
    PURCHASE_REFUND_FAILURE = "purchase.refund_failure"
    PURCHASE_CAPTURE_FAILURE = "purchase.capture_failure"
    PURCHASE_RELEASE_FAILURE = "purchase.release_failure"
    PURCHASE_PENDING_EXECUTE = "purchase.pending_execute"
    PURCHASE_PENDING_CHARGE = "purchase.pending_charge"
    PURCHASE_CANCELLED = "purchase.cancelled"
    PURCHASE_HOLD = "purchase.hold"
    PURCHASE_CAPTURED = "purchase.captured"
    PURCHASE_PENDING_CAPTURE = "purchase.pending_capture"
    PURCHASE_RELEASED = "purchase.released"
    PURCHASE_PENDING_RELEASE = "purchase.pending_release"
    PURCHASE_PREAUTHORIZED = "purchase.preauthorized"
    PURCHASE_PENDING_RECURRING_TOKEN_DELETE = "purchase.pending_recurring_token_delete"
    PURCHASE_RECURRING_TOKEN_DELETED = "purchase.recurring_token_deleted"
    PURCHASE_SUBSCRIPTION_CHARGE_FAILURE = "purchase.subscription_charge_failure"
    PURCHASE_PENDING_REFUND = "purchase.pending_refund"
    PAYMENT_REFUNDED = "payment.refunded"
    BILLING_CLIENT_SUBSCRIPTION_CANCELLED = "billing_template_client.subscription_billing_cancelled"
    PAYOUT_PENDING = "payout.pending"
    PAYOUT_FAILED = "payout.failed"
    PAYOUT_SUCCESS = "payout.success"
    PAYMENT_CHARGED_BACK = "payment.charged_back"
    PURCHASE_VIEWED = "purchase.viewed"
    PURCHASE_SETTLED = "purchase.settled"
    PAYOUT_CREATED = "payout.created"
    PAYMENT_CHARGEBACK_REVERSED = "payment.chargeback_reversed"


class Webhook(_Base):
    id: str
    type: str = ""
    created_on: int = 0
    updated_on: int = 0
    title: str = ""
    callback: str = ""
    events: list[str] = Field(default_factory=list)
    all_events: bool = False
    public_key: str | None = None


class WebhookDeliveryAttempt(_Base):
    attempted_on: str
    error_message: str | None = None


class WebhookDelivery(_Base):
    created_on: str
    delivered_on: str | None = None
    attempts: int = 0
    delivery_attempts: list[WebhookDeliveryAttempt] = Field(default_factory=list)
    url: str = ""
    event: str = ""
    payload: dict[str, Any] | None = None


class WebhookPayload(_Base):
    event_type: str
    data: dict[str, Any] | None = None


class CreateWebhookRequest(_Base):
    title: str
    callback: str
    events: list[str] | None = None
    all_events: bool = False


class PatchWebhookRequest(_Base):
    title: str | None = None
    callback: str | None = None
    events: list[str] | None = None
    all_events: bool | None = None
