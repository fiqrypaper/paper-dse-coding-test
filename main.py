from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.ocr import router
import os
from config.settings import UPLOAD_DIR
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.include_router(router, prefix="/api")
@app.get("/")
def root():
    return {"message": "OCR API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
