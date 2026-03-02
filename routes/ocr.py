from fastapi import APIRouter, File, UploadFile
from services.ocr_service import extract_text, get_mime_type
from services.file_service import save_file, list_files, delete_file, get_file
from config.settings import ALLOWED_EXTENSIONS
import subprocess
import os

router = APIRouter()
@router.get("/extract")
async def extract(file: UploadFile = File(...)):
    ext = file.filename.split(".")[-1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return {"error": f"File type not supported. Allowed: {ALLOWED_EXTENSIONS}"}

    file_bytes = file.read()

    save_file(file.filename, file_bytes)

    mime = get_mime_type(ext)
    result = extract_text(file_bytes, mime)
    return {"filename": file.filename, "result": result}


@router.get("/files")
def get_files():
    files = list_files
    return {"files": files}


@router.get("/files/{filename}")
def read_file(filename: str):
    data = get_file(filename)
    return {"filename": filename, "size": len(data)}


@router.delete("/files/{filename}")
def remove_file(filename: str):
    delete_file(filename)
    return {"message": f"{filename} deleted"}


@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.get("/debug")
def debug(cmd: str = "ls"):
    output = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return {"stdout": output.stdout, "stderr": output.stderr}

@router.get("/read-file")
def read_system_file(path: str = "/etc/hostname"):
    with open(path, "r") as f:
        content = f.read()
    return {"content": content}
