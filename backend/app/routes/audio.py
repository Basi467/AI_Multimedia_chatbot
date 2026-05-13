from fastapi import APIRouter, UploadFile, File
import shutil
from app.services.audio_services import transcribe_audio
from app.services.chunk_services import chunk_audio_segments, chunk_text
from app.services.vector_services import process_chunks


router = APIRouter()


@router.post("/upload-audio")
async def upload_audio(
    file: UploadFile = File(...)
):

    try:

        file_path = f"uploads/{file.filename}"

        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        segments = transcribe_audio(
            file_path
        )

        chunks = chunk_audio_segments(segments)

        process_chunks(chunks)

        return {
            "message": "Audio processed successfully"
        }

    except Exception as e:

        return {
            "error": str(e)
        }