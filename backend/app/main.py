from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.routes.uploads import router as upload_router
from app.routes.chat import router as chat_router
from app.routes.audio import router as audio_router


app = FastAPI()
app.mount("/sample_data", StaticFiles(directory="C:\\Users\\SAMSUNG\\Desktop\\SDE\\sample_data"), name="uploads")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(audio_router)