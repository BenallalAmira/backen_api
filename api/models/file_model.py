from pydantic import BaseModel
from datetime import datetime

class FileMetadataResponse(BaseModel):
    object_name: str
    size: int
    hash_sha256: str | None = None
    content_type: str
    upload_date: str | None = None

    class Config:
        from_attributes = True
