import base64
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from app.core.config import get_settings


def encrypt_document_key(plaintext: bytes) -> dict[str, str]:
    settings = get_settings()
    master_key = base64.b64decode(settings.aes_master_key_base64)
    aesgcm = AESGCM(master_key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext, None)
    return {
        "nonce_b64": base64.b64encode(nonce).decode(),
        "ciphertext_b64": base64.b64encode(ciphertext).decode(),
    }
