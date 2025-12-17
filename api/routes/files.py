from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from api.services.file_service import (
    upload_file_service,
    download_file_service,
    delete_file_service,
    get_metadata_service,
    list_files_service
)

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        return await upload_file_service(file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/download/{filename}")
def download_file(filename: str):
    try:
        path = download_file_service(filename)
        return FileResponse(path, filename=filename)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{filename}")
def delete_file(filename: str):
    try:
        return delete_file_service(filename)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/metadata/{filename}")
def metadata(filename: str):
    try:
        return get_metadata_service(filename)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/list")
def list_files():
    return list_files_service()
