from __future__ import annotations

import base64

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey

from ._exceptions import DodeSoftSignatureError


def verify_signature(raw_body: bytes, signature_b64: str, public_key_pem: str) -> bool:
    """
    Verifies the X-Signature header on a DodeSoft callback or webhook.

    Returns True if the signature is valid, False otherwise.
    Raises DodeSoftSignatureError on malformed inputs (bad key, bad base64).
    """
    if not raw_body or not signature_b64 or not public_key_pem:
        raise DodeSoftSignatureError("raw_body, signature_b64, and public_key_pem are all required")

    try:
        sig = base64.b64decode(signature_b64)
    except Exception as exc:
        raise DodeSoftSignatureError(f"Invalid base64 signature: {exc}") from exc

    try:
        pub_key = serialization.load_pem_public_key(public_key_pem.encode())
    except Exception as exc:
        raise DodeSoftSignatureError(f"Failed to load public key: {exc}") from exc

    if not isinstance(pub_key, RSAPublicKey):
        raise DodeSoftSignatureError("Public key must be an RSA key")

    try:
        pub_key.verify(sig, raw_body, padding.PKCS1v15(), hashes.SHA256())
        return True
    except Exception:
        return False


def verify_signature_or_raise(raw_body: bytes, signature_b64: str, public_key_pem: str) -> None:
    """Like verify_signature but raises DodeSoftSignatureError on failure."""
    if not verify_signature(raw_body, signature_b64, public_key_pem):
        raise DodeSoftSignatureError("Signature verification failed")
