import os
from minioo.minio_client import upload_file, download_file, delete_file, get_file_metadata, client, DEFAULT_BUCKET

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
BUCKET = DEFAULT_BUCKET

async def upload_file_service(file):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    return upload_file(BUCKET, file_path, file.filename)

def download_file_service(filename):
    path = os.path.join(UPLOAD_DIR, f"download_{filename}")
    download_file(BUCKET, filename, path)
    return path

def delete_file_service(filename):
    delete_file(BUCKET, filename)
    return {"message": f"Fichier '{filename}' supprimé"}

def get_metadata_service(filename):
    return get_file_metadata(BUCKET, filename)

def list_files_service():
    objects = client.list_objects(BUCKET)
    return [{"object_name": obj.object_name, "size": obj.size, "content_type": obj.content_type} for obj in objects]
