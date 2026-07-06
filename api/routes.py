from fastapi import APIRouter
from graph.builder import graph
from langchain.messages import HumanMessage
from pydantic import BaseModel

class ChatRequest(BaseModel):
  message: str

router = APIRouter()

@router.post("/chat")
async def chat(req: ChatRequest):
  result = graph.invoke({
    "user_query": req.message
  })
  return result
