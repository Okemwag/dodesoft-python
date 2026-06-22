from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class _Base(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="allow")


class ClientDetails(_Base):
    email: str
    phone: str | None = None
    full_name: str | None = Field(None, alias="full_name")
    personal_code: str | None = None
    street_address: str | None = None
    country: str | None = None
    city: str | None = None
    zip_code: str | None = None
    state: str | None = None
    legal_name: str | None = None
    brand_name: str | None = None


class Product(_Base):
    name: str
    price: int
    quantity: str | None = None
    discount: int | None = None
    tax_percent: str | None = None
    category: str | None = None


class PaymentDetails(_Base):
    amount: int = 0
    currency: str = ""
    is_outgoing: bool = False
    payment_type: str | None = None
    net_amount: int | None = None
    fee_amount: int | None = None
    paid_on: int | None = None


class StatusEntry(_Base):
    status: str
    timestamp: int


class TransactionAttempt(_Base):
    created_on: int = 0
    error: dict | None = None


class TransactionData(_Base):
    payment_method: str | None = None
    attempts: list[TransactionAttempt] = Field(default_factory=list)


class RelatedObject(_Base):
    type: str
    id: str


class PublicKeyResponse(_Base):
    public_key: str


class PaymentMethodsResponse(_Base):
    available_payment_methods: list[str] = Field(default_factory=list)


class ClientRecord(_Base):
    type: str = ""
    id: str = ""
    created_on: int = 0
    updated_on: int = 0
    email: str = ""
    phone: str | None = None
    full_name: str | None = None
    country: str | None = None
    city: str | None = None


class RecurringToken(_Base):
    id: str = ""
    payment_method: str = ""
    description: str = ""


class BillingTemplateClientStatus(StrEnum):
    PENDING = "pending"
    INACTIVE = "inactive"
    ACTIVE = "active"
    SUBSCRIPTION_PAUSED = "subscription_paused"
