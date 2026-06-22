from __future__ import annotations

from .._internal.http import AsyncTransport, SyncTransport
from ..models.common import ClientDetails, ClientRecord, RecurringToken


class ClientsResource:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def create(self, details: ClientDetails) -> ClientRecord:
        resp = self._t.post("/clients/", json=details.model_dump(exclude_none=True))
        return ClientRecord.model_validate(resp.json())

    def list(self) -> list[ClientRecord]:
        resp = self._t.get("/clients/")
        return [ClientRecord.model_validate(r) for r in resp.json()]

    def get(self, id: str) -> ClientRecord:
        resp = self._t.get(f"/clients/{id}/")
        return ClientRecord.model_validate(resp.json())

    def update(self, id: str, details: ClientDetails) -> ClientRecord:
        resp = self._t.put(f"/clients/{id}/", json=details.model_dump(exclude_none=True))
        return ClientRecord.model_validate(resp.json())

    def patch(self, id: str, details: ClientDetails) -> ClientRecord:
        resp = self._t.patch(f"/clients/{id}/", json=details.model_dump(exclude_none=True))
        return ClientRecord.model_validate(resp.json())

    def delete(self, id: str) -> None:
        self._t.delete(f"/clients/{id}/")

    def list_recurring_tokens(self, client_id: str) -> list[RecurringToken]:
        resp = self._t.get(f"/clients/{client_id}/recurring_tokens/")
        return [RecurringToken.model_validate(r) for r in resp.json()]

    def get_recurring_token(self, client_id: str, token_id: str) -> RecurringToken:
        resp = self._t.get(f"/clients/{client_id}/recurring_tokens/{token_id}/")
        return RecurringToken.model_validate(resp.json())

    def delete_recurring_token(self, client_id: str, token_id: str) -> None:
        self._t.delete(f"/clients/{client_id}/recurring_tokens/{token_id}/")


class AsyncClientsResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(self, details: ClientDetails) -> ClientRecord:
        resp = await self._t.post("/clients/", json=details.model_dump(exclude_none=True))
        return ClientRecord.model_validate(resp.json())

    async def list(self) -> list[ClientRecord]:
        resp = await self._t.get("/clients/")
        return [ClientRecord.model_validate(r) for r in resp.json()]

    async def get(self, id: str) -> ClientRecord:
        resp = await self._t.get(f"/clients/{id}/")
        return ClientRecord.model_validate(resp.json())

    async def update(self, id: str, details: ClientDetails) -> ClientRecord:
        resp = await self._t.put(f"/clients/{id}/", json=details.model_dump(exclude_none=True))
        return ClientRecord.model_validate(resp.json())

    async def patch(self, id: str, details: ClientDetails) -> ClientRecord:
        resp = await self._t.patch(f"/clients/{id}/", json=details.model_dump(exclude_none=True))
        return ClientRecord.model_validate(resp.json())

    async def delete(self, id: str) -> None:
        await self._t.delete(f"/clients/{id}/")

    async def list_recurring_tokens(self, client_id: str) -> list[RecurringToken]:
        resp = await self._t.get(f"/clients/{client_id}/recurring_tokens/")
        return [RecurringToken.model_validate(r) for r in resp.json()]

    async def get_recurring_token(self, client_id: str, token_id: str) -> RecurringToken:
        resp = await self._t.get(f"/clients/{client_id}/recurring_tokens/{token_id}/")
        return RecurringToken.model_validate(resp.json())

    async def delete_recurring_token(self, client_id: str, token_id: str) -> None:
        await self._t.delete(f"/clients/{client_id}/recurring_tokens/{token_id}/")
