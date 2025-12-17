from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from api.routes.files import router as files_router

app = FastAPI(
    title="MinIO File API",
    description="Microservice de gestion de fichiers avec MinIO",
    version="1.0.0"
)

# Autoriser le HTML/JS local à accéder à l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou ["http://localhost:5500"] si tu utilises Live Server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(files_router, prefix="/files", tags=["Files"])

@app.get("/")
def root():
    return {"message": "API MinIO opérationnelle"}
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
