import os
import base64
from typing import Generator
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding

BACKEND = default_backend()
CHUNK_SIZE = 64 * 1024  # 64KB chunks

# Global server key for demonstration (in prod, load from vault)
# Generating a new key on restart means old signatures might fail verification if we used this for that.
# But here we just want to demonstrate signing.
SERVER_PRIVATE_KEY = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
    backend=BACKEND
)
SERVER_PUBLIC_KEY = SERVER_PRIVATE_KEY.public_key()

class EncryptionService:
    def __init__(self, key: bytes):
        """
        Initialize with a 32-byte key (AES-256).
        """
        if len(key) != 32:
            raise ValueError("Key must be 32 bytes for AES-256")
        self.key = key

    def encrypt_stream(self, file_stream) -> Generator[bytes, None, None]:
        """
        Generates an encrypted stream.
        Prefixes the stream with the 16-byte nonce (IV).
        """
        nonce = os.urandom(16)
        yield nonce
        
        cipher = Cipher(algorithms.AES(self.key), modes.CTR(nonce), backend=BACKEND)
        encryptor = cipher.encryptor()
        
        while True:
            chunk = file_stream.read(CHUNK_SIZE)
            if not chunk:
                break
            yield encryptor.update(chunk)
        
        yield encryptor.finalize()

    def decrypt_stream(self, file_stream, file_size: int) -> Generator[bytes, None, None]:
        """
        Generates a decrypted stream.
        Reads the first 16 bytes as nonce.
        """
        # Read nonce
        nonce = file_stream.read(16)
        if len(nonce) != 16:
            raise ValueError("Invalid file format: missing nonce")

        cipher = Cipher(algorithms.AES(self.key), modes.CTR(nonce), backend=BACKEND)
        decryptor = cipher.decryptor()
        
        # We've read 16 bytes already
        bytes_read = 16
        
        while bytes_read < file_size:
            # Determine read size
            chunk = file_stream.read(CHUNK_SIZE)
            if not chunk:
                break
            bytes_read += len(chunk)
            yield decryptor.update(chunk)
            
        yield decryptor.finalize()

def generate_key() -> bytes:
    return os.urandom(32)

def sign_data(data: bytes) -> str:
    """
    Sign data using server private key. Returns Base64 encoded signature.
    """
    signature = SERVER_PRIVATE_KEY.sign(
        data,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    return base64.b64encode(signature).decode()

def sign_digest(digest: bytes) -> str:
    """
    Sign a pre-computed SHA256 digest.
    """
    from cryptography.hazmat.primitives.asymmetric.utils import Prehashed
    signature = SERVER_PRIVATE_KEY.sign(
        digest,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        Prehashed(hashes.SHA256())
    )
    return base64.b64encode(signature).decode()

def verify_signature(data: bytes, signature_b64: str) -> bool:
    """
    Verify signature using server public key.
    """
    try:
        signature = base64.b64decode(signature_b64)
        SERVER_PUBLIC_KEY.verify(
            signature,
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except Exception:
        return False
