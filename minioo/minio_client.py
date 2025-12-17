from minio import Minio
from minio.error import S3Error
import hashlib, mimetypes, os
from datetime import datetime

MINIO_ENDPOINT = "minio:9000"  # correspond au nom du service docker-compose
MINIO_ACCESS_KEY = "admin"
MINIO_SECRET_KEY = "password"
MINIO_SECURE = False
DEFAULT_BUCKET = "files"

ALLOWED_CONTENT_TYPES = ["text/plain","image/png","image/jpeg","application/pdf"]

client = Minio(MINIO_ENDPOINT, access_key=MINIO_ACCESS_KEY, secret_key=MINIO_SECRET_KEY, secure=MINIO_SECURE)

def create_bucket_if_not_exists(bucket_name: str = DEFAULT_BUCKET) -> bool:
    if not client.bucket_exists(bucket_name):
        client.make_bucket(bucket_name)
    return True

def calculate_sha256(file_path: str) -> str:
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

def get_content_type(file_path: str) -> str:
    content_type, _ = mimetypes.guess_type(file_path)
    return content_type or "application/octet-stream"

def validate_content_type(file_path: str) -> str:
    content_type = get_content_type(file_path)
    if content_type not in ALLOWED_CONTENT_TYPES:
        raise Exception(f"Content-Type non autorisé : {content_type}")
    return content_type

def upload_file(bucket_name: str, file_path: str, object_name: str) -> dict:
    create_bucket_if_not_exists(bucket_name)
    if not os.path.exists(file_path):
        raise Exception("Fichier introuvable")
    content_type = validate_content_type(file_path)
    file_size = os.path.getsize(file_path)
    file_hash = calculate_sha256(file_path)
    client.fput_object(bucket_name, object_name, file_path, content_type=content_type)
    return {"bucket": bucket_name, "object_name": object_name, "size": file_size, "hash_sha256": file_hash, "content_type": content_type, "upload_date": datetime.utcnow().isoformat()}

def download_file(bucket_name: str, object_name: str, destination_path: str) -> bool:
    client.fget_object(bucket_name, object_name, destination_path)
    return True

def delete_file(bucket_name: str, object_name: str) -> bool:
    client.remove_object(bucket_name, object_name)
    return True

def get_file_metadata(bucket_name: str, object_name: str) -> dict:
    stat = client.stat_object(bucket_name, object_name)
    return {"object_name": object_name, "size": stat.size, "content_type": stat.content_type, "last_modified": stat.last_modified.isoformat(), "etag": stat.etag}

