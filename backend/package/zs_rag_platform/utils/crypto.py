from __future__ import annotations

import base64
import hashlib
import os

from cryptography.fernet import Fernet, InvalidToken

from zs_rag_platform.utils.logging_config import logger

_MODEL_CONFIG_SECRET_ENV = "MODEL_CONFIG_SECRET_KEY"
_FALLBACK_SECRET_ENV = "JWT_SECRET_KEY"
_FALLBACK_SECRET_VALUE = "zs_rag_platform_secure_key"


def _normalize_fernet_key(raw_secret: str) -> bytes:
    secret = (raw_secret or "").strip()
    if not secret:
        raise ValueError("empty secret")

    try:
        decoded = base64.urlsafe_b64decode(secret.encode())
        if len(decoded) == 32:
            return secret.encode()
    except Exception:
        pass

    return base64.urlsafe_b64encode(hashlib.sha256(secret.encode("utf-8")).digest())


def get_model_config_cipher() -> Fernet:
    raw_secret = os.getenv(_MODEL_CONFIG_SECRET_ENV) or os.getenv(_FALLBACK_SECRET_ENV) or _FALLBACK_SECRET_VALUE
    return Fernet(_normalize_fernet_key(raw_secret))


def encrypt_model_api_key(api_key: str) -> str:
    api_key = (api_key or "").strip()
    if not api_key:
        return ""
    cipher = get_model_config_cipher()
    return cipher.encrypt(api_key.encode("utf-8")).decode("utf-8")


def decrypt_model_api_key(encrypted_api_key: str | None) -> str:
    encrypted_api_key = (encrypted_api_key or "").strip()
    if not encrypted_api_key:
        return ""

    cipher = get_model_config_cipher()
    try:
        return cipher.decrypt(encrypted_api_key.encode("utf-8")).decode("utf-8")
    except InvalidToken as e:
        logger.error("Failed to decrypt model API key: invalid secret key or corrupted ciphertext")
        raise ValueError("Failed to decrypt model API key") from e


def mask_secret(secret: str) -> str:
    secret = (secret or "").strip()
    if not secret:
        return ""
    if len(secret) <= 8:
        return "*" * len(secret)
    return f"{secret[:4]}***{secret[-4:]}"
