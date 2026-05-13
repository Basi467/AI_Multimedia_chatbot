from fastapi import APIRouter, File, UploadFile
import shutil

from app.services.audio_services import transcribe_audio
from app.services.pdf_services import extract_text_from_pdf
from app.services.chunk_services import chunk_text, chunk_audio_segments
from app.services.vector_services import (
    process_chunks
)
from app.services.video_services import extract_audio_from_video
from app.services.ai_services import generate_answer
import app.services.vector_services as vs

router = APIRouter()


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    try:

        file_path = f"C:\\Users\\SAMSUNG\\Desktop\\SDE\\sample_data\\{file.filename}"

        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        # PDF Processing

        if (
            file.content_type ==
            "application/pdf"
        ):

            text = extract_text_from_pdf(
                file_path
            )

            chunks = chunk_text(text)

        # Audio Processing

        elif (
            file.content_type.startswith(
                "audio/"
            )
        ):

            segments = transcribe_audio(
                file_path
            )

            chunks = chunk_audio_segments(
                segments
            )
        # Video Processing
        elif (
            file.content_type.startswith(
                "video/"
            )
        ):
            video_name = file.filename.split(".", 1)[0]    
            audio_path = (
                f"C:\\Users\\SAMSUNG\\Desktop\\SDE\\sample_data\\{video_name}.mp3"
            )

            extract_audio_from_video(
                file_path,
                audio_path
            )

            segments = transcribe_audio(
                audio_path
            )

            chunks = chunk_audio_segments(
                segments
            )

        else:

            return {
                "error":
                "Unsupported file type"
            }

        process_chunks(chunks)
        summary_text = ""

        for chunk in chunks[:5]:

            if isinstance(chunk, dict):

                summary_text += (
                    chunk["text"] + "\n"
                )

            else:

                summary_text += (
                    str(chunk) + "\n"
                )

        vs.document_summary = generate_answer(

            "Summarize this content briefly",

            summary_text

        )

        return {
            "message":
            "File processed successfully"
        }

    except Exception as e:

        return {
            "error": str(e)
        }
@router.get("/summary")
async def get_summary():

        return {

            "summary": vs.document_summary

        }