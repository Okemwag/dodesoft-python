from __future__ import annotations

import httpx

from .._exceptions import DodeSoftApiError, DodeSoftNetworkError

_DEFAULT_BASE_URL = "https://gate.dodesoft.com/api/v1"


def _build_headers(api_key: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }


def _raise_for_status(response: httpx.Response) -> None:
    if response.is_success:
        return
    raw = response.text
    code: str | None = None
    message: str | None = None
    try:
        body = response.json()
        if all_err := body.get("__all__"):
            code = all_err.get("code")
            message = all_err.get("message")
    except Exception:
        message = raw
    raise DodeSoftApiError(
        status_code=response.status_code,
        code=code,
        message=message or raw,
        raw=raw,
    )


class SyncTransport:
    def __init__(self, api_key: str, base_url: str, client: httpx.Client | None = None) -> None:
        self._base_url = base_url.rstrip("/")
        self._client = client or httpx.Client(
            headers=_build_headers(api_key),
            timeout=30.0,
        )

    def request(self, method: str, path: str, **kwargs) -> httpx.Response:
        try:
            response = self._client.request(method, self._base_url + path, **kwargs)
        except httpx.TransportError as exc:
            raise DodeSoftNetworkError(str(exc)) from exc
        _raise_for_status(response)
        return response

    def get(self, path: str, params: dict | None = None) -> httpx.Response:
        return self.request("GET", path, params=params)

    def post(self, path: str, json: dict | None = None) -> httpx.Response:
        return self.request("POST", path, json=json)

    def put(self, path: str, json: dict | None = None) -> httpx.Response:
        return self.request("PUT", path, json=json)

    def patch(self, path: str, json: dict | None = None) -> httpx.Response:
        return self.request("PATCH", path, json=json)

    def delete(self, path: str) -> httpx.Response:
        return self.request("DELETE", path)

    def close(self) -> None:
        self._client.close()


class AsyncTransport:
    def __init__(self, api_key: str, base_url: str, client: httpx.AsyncClient | None = None) -> None:
        self._base_url = base_url.rstrip("/")
        self._client = client or httpx.AsyncClient(
            headers=_build_headers(api_key),
            timeout=30.0,
        )

    async def request(self, method: str, path: str, **kwargs) -> httpx.Response:
        try:
            response = await self._client.request(method, self._base_url + path, **kwargs)
        except httpx.TransportError as exc:
            raise DodeSoftNetworkError(str(exc)) from exc
        _raise_for_status(response)
        return response

    async def get(self, path: str, params: dict | None = None) -> httpx.Response:
        return await self.request("GET", path, params=params)

    async def post(self, path: str, json: dict | None = None) -> httpx.Response:
        return await self.request("POST", path, json=json)

    async def put(self, path: str, json: dict | None = None) -> httpx.Response:
        return await self.request("PUT", path, json=json)

    async def patch(self, path: str, json: dict | None = None) -> httpx.Response:
        return await self.request("PATCH", path, json=json)

    async def delete(self, path: str) -> httpx.Response:
        return await self.request("DELETE", path)

    async def aclose(self) -> None:
        await self._client.aclose()
