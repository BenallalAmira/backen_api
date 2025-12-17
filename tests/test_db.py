from db.database import engine
from db.models import Base, FileMetadata
from datetime import datetime

def test_create_metadata():
    Base.metadata.create_all(bind=engine)

    file = FileMetadata(
        filename="test.txt",
        size=123,
        hash_sha256="abc123",
        content_type="text/plain",
        upload_date=datetime.utcnow()
    )

    assert file.filename == "test.txt"
    assert file.size == 123
