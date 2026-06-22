from __future__ import annotations

from enum import StrEnum

from pydantic import Field

from .common import _Base, ClientDetails, PaymentDetails, TransactionData


class PayoutStatus(StrEnum):
    INITIALIZED = "initialized"
    PENDING = "pending"
    ERROR = "error"
    SUCCESS = "success"


class Payout(_Base):
    id: str
    type: str = ""
    created_on: int = 0
    updated_on: int = 0
    payment: PaymentDetails | None = None
    client: ClientDetails | None = None
    transaction_data: TransactionData | None = None
    status: PayoutStatus = PayoutStatus.INITIALIZED
    status_history: list[dict] = Field(default_factory=list)
    brand_id: str = ""
    reference: str = ""
    is_test: bool = False
    execution_url: str | None = None


class CreatePayoutRequest(_Base):
    payment: PaymentDetails
    client: ClientDetails
    brand_id: str
    reference: str | None = None
    payout_method_whitelist: list[str] | None = None
