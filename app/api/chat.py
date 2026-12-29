import logging

from fastapi import APIRouter, HTTPException, status

from app.api.schemas import ChatRequest, ChatResponse
from app.generation.generator import generate_answer

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
)
def chat(request: ChatRequest) -> ChatResponse:
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Question cannot be empty.",
        )

    try:
        answer = generate_answer(question)
        return ChatResponse(answer=answer)

    except Exception:
        logger.exception("Error generating chat response.")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while generating the response.",
        ) from None
