from fastapi import APIRouter
from pydantic import BaseModel

from app.database import chat_collection
from app.services.vector_services import search_query
from app.services.ai_services import generate_answer

router = APIRouter()


class chatrequest(BaseModel):
    query: str


@router.post("/chat")
async def chat(request: chatrequest):

    results = search_query(request.query)

    context_parts = []

    for result in results:

        if isinstance(result, dict):

            context_parts.append(
                result["text"]
            )

        else:

            context_parts.append(
                result
            )

    context = "\n".join(
        context_parts
    )

    answer = generate_answer(
        request.query,
        context
    )

    # ONLY SAVE SIMPLE DATA

    try:

        chat_collection.insert_one({

            "question": request.query,

            "answer": answer

        })

    except Exception as e:

        print("MongoDB Save Error:", e)

    return {

        "answer": answer,

        "results": results

    }


@router.get("/history")
async def get_history():

    chats = list(

        chat_collection.find(
            {},
            {"_id": 0}
        )

    )

    return {

        "history": chats

    }