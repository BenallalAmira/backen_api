from sqlalchemy.orm import Session
from db.models import FileMetadata

def create_metadata(db: Session, data: dict):
    file = FileMetadata(**data)
    db.add(file)
    db.commit()
    return file
