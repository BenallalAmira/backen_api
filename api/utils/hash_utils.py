import hashlib

def calculate_sha256(content: bytes) -> str:
    sha256 = hashlib.sha256()
    sha256.update(content)
    return sha256.hexdigest()
