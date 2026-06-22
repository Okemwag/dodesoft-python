from __future__ import annotations

from typing import Any

from .._internal.http import AsyncTransport, SyncTransport


class AccountResource:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def balance(self) -> dict[str, Any]:
        """Returns the flat account balance from GET /balance/."""
        resp = self._t.get("/balance/")
        return resp.json()

    def balance_by_currency(self, since: int | None = None) -> dict[str, Any]:
        """Returns per-currency balance totals from GET /account/json/balance/."""
        params = {"from": since} if since is not None else None
        resp = self._t.get("/account/json/balance/", params=params)
        return resp.json()

    def turnover(self) -> dict[str, Any]:
        """Returns company turnover data from GET /account/json/turnover/."""
        resp = self._t.get("/account/json/turnover/")
        return resp.json()

    def create_statement(self, req: dict[str, Any]) -> dict[str, Any]:
        resp = self._t.post("/company_statements/", json=req)
        return resp.json()

    def list_statements(self) -> list[dict[str, Any]]:
        resp = self._t.get("/company_statements/")
        return resp.json()

    def get_statement(self, id: str) -> dict[str, Any]:
        resp = self._t.get(f"/company_statements/{id}/")
        return resp.json()

    def cancel_statement(self, id: str) -> dict[str, Any]:
        resp = self._t.post(f"/company_statements/{id}/cancel/")
        return resp.json()


class AsyncAccountResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def balance(self) -> dict[str, Any]:
        resp = await self._t.get("/balance/")
        return resp.json()

    async def balance_by_currency(self, since: int | None = None) -> dict[str, Any]:
        params = {"from": since} if since is not None else None
        resp = await self._t.get("/account/json/balance/", params=params)
        return resp.json()

    async def turnover(self) -> dict[str, Any]:
        resp = await self._t.get("/account/json/turnover/")
        return resp.json()

    async def create_statement(self, req: dict[str, Any]) -> dict[str, Any]:
        resp = await self._t.post("/company_statements/", json=req)
        return resp.json()

    async def list_statements(self) -> list[dict[str, Any]]:
        resp = await self._t.get("/company_statements/")
        return resp.json()

    async def get_statement(self, id: str) -> dict[str, Any]:
        resp = await self._t.get(f"/company_statements/{id}/")
        return resp.json()

    async def cancel_statement(self, id: str) -> dict[str, Any]:
        resp = await self._t.post(f"/company_statements/{id}/cancel/")
        return resp.json()
