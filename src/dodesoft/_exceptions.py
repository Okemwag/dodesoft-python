from __future__ import annotations


class DodeSoftError(Exception):
    """Base class for all DodeSoft SDK exceptions."""


class DodeSoftApiError(DodeSoftError):
    def __init__(self, *, status_code: int, code: str | None, message: str, raw: str) -> None:
        self.status_code = status_code
        self.code = code
        self.message = message
        self.raw = raw
        display = f"[{code}] " if code else ""
        super().__init__(f"DodeSoft API error {status_code}: {display}{message}")


class DodeSoftNetworkError(DodeSoftError):
    pass


class DodeSoftSignatureError(DodeSoftError):
    pass
