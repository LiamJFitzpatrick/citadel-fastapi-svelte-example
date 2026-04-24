from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import AsyncOpenAI
from typing import List, Dict
import json

app = FastAPI(title="Custom LLM Gateway")

# Allow CORS for local Svelte development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:8080"], # Svelte default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    base_url: str
    api_key: str
    model: str
    messages: List[Dict[str, str]]

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        # Initialize the OpenAI client with the user's custom config
        client = AsyncOpenAI(
            base_url=request.base_url,
            # Provide a dummy key if empty, as some local endpoints require a non-empty string
            api_key=request.api_key if request.api_key else "sk-no-key-required" 
        )

        # Create streaming response
        async def generate_stream():
            try:
                stream = await client.chat.completions.create(
                    model=request.model,
                    messages=request.messages,
                    stream=True
                )
                
                async for chunk in stream:
                    if chunk.choices[0].delta.content is not None:
                        yield chunk.choices[0].delta.content
            except Exception as e:
                yield f"Error: {str(e)}"

        return StreamingResponse(
            generate_stream(),
            media_type="text/plain"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
