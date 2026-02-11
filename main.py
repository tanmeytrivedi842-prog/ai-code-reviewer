from fastapi import FastAPI
from pydantic import BaseModel
from reviewer import review_code
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="AI Code Reviewer API")

class CodeRequest(BaseModel):
    language: str
    code: str


@app.get("/")
def home():
    return {"message": "AI Code Reviewer is Live 🚀"}


@app.post("/review-code")
def review(request: CodeRequest):
    result = review_code(request.language, request.code)
    return result
