# dodesoft

The official Python SDK for the [DodeSoft](https://dodesoft.com) payment gateway.

[![PyPI](https://img.shields.io/pypi/v/dodesoft)](https://pypi.org/project/dodesoft/)
[![Python](https://img.shields.io/badge/python-3.13%2B-blue)](https://python.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## Requirements

- Python 3.13 or later

## Installation

```bash
pip install dodesoft
```

## Quick start

```python
import os
from dodesoft import DodeSoft
from dodesoft.models import CreatePurchaseRequest, PurchaseDetails, ClientDetails, Product

client = DodeSoft(api_key=os.environ["DODESOFT_API_KEY"])

purchase = client.purchases.create(
    CreatePurchaseRequest(
        brand_id="your-brand-id",
        purchase=PurchaseDetails(
            currency="EUR",
            total=1000,       # €10.00 — amounts are always in minor units
            products=[Product(name="T-shirt", price=1000)],
        ),
        client=ClientDetails(email="customer@example.com"),
        success_redirect="https://yourstore.com/success",
        failure_redirect="https://yourstore.com/failure",
    )
)

print("Checkout URL:", purchase.checkout_url)
client.close()
```

Use the client as a context manager to ensure the connection pool is cleaned up:

```python
with DodeSoft(api_key="sk_live_...") as client:
    purchase = client.purchases.create(...)
```

### Async usage

Every resource has a full async counterpart via `AsyncDodeSoft`:

```python
import asyncio
from dodesoft import AsyncDodeSoft

async def main():
    async with AsyncDodeSoft(api_key="sk_live_...") as client:
        purchase = await client.purchases.create(...)
        print(purchase.checkout_url)

asyncio.run(main())
```

## Authentication

Pass your **secret key** via the `api_key` parameter or the `DODESOFT_API_KEY` environment variable. Never expose this key to end-users.

```python
# Explicit
client = DodeSoft(api_key="sk_live_...")

# From environment (recommended)
client = DodeSoft()  # reads DODESOFT_API_KEY automatically
```

## Configuration

```python
import httpx
from dodesoft import DodeSoft

client = DodeSoft(
    api_key    = "sk_live_...",
    base_url   = "https://gate.dodesoft.com/api/v1",  # default
    http_client= httpx.Client(timeout=30.0),
)
```

## Resources

### Purchases

```python
# Create a hosted-checkout purchase
purchase = client.purchases.create(CreatePurchaseRequest(...))

# Retrieve
purchase = client.purchases.get("purchase-id")

# Cancel
purchase = client.purchases.cancel("purchase-id")

# Capture a pre-authorised amount (partial or full)
purchase = client.purchases.capture("purchase-id", CaptureRequest(amount=500))

# Release a pre-authorisation
purchase = client.purchases.release("purchase-id")

# Charge via recurring token
purchase = client.purchases.charge("purchase-id", ChargeRequest(recurring_token="token-id"))

# Refund (full or partial — omit amount for full refund)
payment = client.purchases.refund("purchase-id", RefundRequest(amount=500))

# Delete recurring token
purchase = client.purchases.delete_recurring_token("purchase-id")

# Mark as paid (admin use only)
purchase = client.purchases.mark_as_paid("purchase-id", MarkAsPaidRequest(paid_on=1700000000))

# Resend invoice email
purchase = client.purchases.resend_invoice("purchase-id")
```

#### Purchase status

```python
from dodesoft.models import PurchaseStatus

if purchase.status.is_final:
    # paid, cancelled, expired, refunded, or released
    pass

if purchase.status.is_pending:
    # one of the pending_* states
    pass
```

### Payment Methods

```python
methods = client.payment_methods.list(
    brand_id="your-brand-id",
    currency="EUR",
    country="DE",
)
```

### Payouts

```python
# Available payout methods
methods = client.payouts.list_methods()

# Create a payout
payout = client.payouts.create(CreatePayoutRequest(
    brand_id="your-brand-id",
    payment=PaymentDetails(amount=5000, currency="EUR"),
    client=ClientDetails(email="recipient@example.com"),
))

# Retrieve
payout = client.payouts.get("payout-id")
```

### Clients

```python
# Create a stored client profile
record = client.clients.create(ClientDetails(
    email="customer@example.com",
    full_name="Jane Doe",
    country="DE",
))

# CRUD
records = client.clients.list()
record  = client.clients.get("client-id")
record  = client.clients.update("client-id", details)
record  = client.clients.patch("client-id", details)
client.clients.delete("client-id")

# Recurring tokens
tokens = client.clients.list_recurring_tokens("client-id")
token  = client.clients.get_recurring_token("client-id", "token-id")
client.clients.delete_recurring_token("client-id", "token-id")
```

### Webhooks

```python
from dodesoft.models import WebhookEvent

# Create
webhook = client.webhooks.create(CreateWebhookRequest(
    title="Order events",
    callback="https://yoursite.com/webhooks/dodesoft",
    events=[WebhookEvent.PURCHASE_PAID, WebhookEvent.PAYMENT_REFUNDED],
))

# CRUD
webhooks  = client.webhooks.list()
webhook   = client.webhooks.get("webhook-id")
webhook   = client.webhooks.update("webhook-id", req)
webhook   = client.webhooks.patch("webhook-id", patch_req)
client.webhooks.delete("webhook-id")

# Delivery history
deliveries = client.webhooks.deliveries("webhook-id", source_type="purchase")
```

### Billing

```python
# Send one-off invoices (body shape is merchant-defined)
result = client.billing.create_invoices({...})

# Templates
template  = client.billing.create_template({...})
templates = client.billing.list_templates()
template  = client.billing.get_template("template-id")
template  = client.billing.update_template("template-id", {...})
client.billing.delete_template("template-id")

# Send invoice from template
result = client.billing.send_invoice("template-id", {...})

# Subscribers
result = client.billing.add_subscriber("template-id", {"client_id": "...", "is_subscription": True})
subs   = client.billing.list_subscribers("template-id")
sub    = client.billing.get_subscriber("template-id", "client-id")
sub    = client.billing.update_subscriber("template-id", "client-id", {"status": "active"})
```

### Account

```python
# Flat account balance
balance = client.account.balance()

# Per-currency balance totals, optionally filtered from a Unix timestamp
balance = client.account.balance_by_currency(since=1700000000)
balance = client.account.balance_by_currency()   # all time

# Turnover
turnover = client.account.turnover()

# Company statements
stmt  = client.account.create_statement({...})
stmts = client.account.list_statements()
stmt  = client.account.get_statement("statement-id")
stmt  = client.account.cancel_statement("statement-id")
```

## Webhook verification

DodeSoft signs every webhook delivery with an RSA PKCS#1 v1.5 / SHA-256 signature in the `X-Signature` header.

```python
from dodesoft import verify_signature, verify_signature_or_raise
from dodesoft.models import WebhookEvent

# In your framework handler (FastAPI, Django, Flask, etc.)
def handle_dodesoft_webhook(raw_body: bytes, x_signature: str):
    public_key_pem = client.webhooks.get_public_key().public_key.encode()

    # Raises DodeSoftSignatureError if invalid
    payload = client.webhooks.parse_verified(raw_body, x_signature, public_key_pem)

    if payload.event == WebhookEvent.PURCHASE_PAID:
        fulfil_order(payload.purchase_id)
    elif payload.event == WebhookEvent.PAYMENT_REFUNDED:
        process_refund(payload.purchase_id)
```

Verify without parsing:

```python
# Returns bool
ok = verify_signature(raw_body, x_signature, public_key_pem)

# Raises DodeSoftSignatureError
verify_signature_or_raise(raw_body, x_signature, public_key_pem)
```

## Error handling

```python
from dodesoft import DodeSoftApiError, DodeSoftNetworkError, DodeSoftSignatureError

try:
    purchase = client.purchases.create(req)
except DodeSoftApiError as e:
    print(f"API error {e.status_code} — {e.code}: {e.message}")
except DodeSoftNetworkError as e:
    print(f"Network error: {e}")
except DodeSoftSignatureError as e:
    print(f"Invalid webhook signature: {e}")
```

| Exception | When raised |
|---|---|
| `DodeSoftApiError` | Non-2xx HTTP response from the API |
| `DodeSoftNetworkError` | I/O failure before a response was received |
| `DodeSoftSignatureError` | Webhook signature verification failed |

## Money amounts

All monetary values are plain `int` in the **minor currency unit** (e.g. cents for EUR/USD). `1000` = €10.00. There are no `float` amounts anywhere in the API.

## Type safety

All request and response objects are [Pydantic v2](https://docs.pydantic.dev/latest/) models. Unknown fields from the API are preserved via `extra="allow"`, ensuring forward compatibility as DodeSoft adds fields.

```python
from dodesoft.models import Purchase

purchase = client.purchases.get("purchase-id")
assert isinstance(purchase, Purchase)
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Type-check
mypy src

# Lint
ruff check src
```

## License

MIT
