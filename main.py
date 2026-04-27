import uvicorn
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os

# Initialize the app and the Gemini client
app = FastAPI(title="Gemini Streaming API")

# ---------- Load Environment Variables ----------
load_dotenv()  # Loads variables from .env file

# Fetch API Key
g_key = os.getenv("g") 

#safety check
if not g_key:
    raise ValueError("API keys not found. Check your .env file.")

client = genai.Client(api_key=g_key)

# Define the request body
class ChatRequest(BaseModel):
    prompt: str

# Generator function to yield chunks from Gemini
def generate_gemini_stream(prompt: str):
    response = client.models.generate_content_stream(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    
    for chunk in response:
        if chunk.text:
            # Yield each piece of text as it generates
            yield chunk.text

@app.post("/stream-response")
async def stream_response_endpoint(request: ChatRequest):
    # Pass the generator function to StreamingResponse
    # Using text/event-stream or text/plain allows clients to read the stream
    return StreamingResponse(
        generate_gemini_stream(request.prompt), 
        media_type="text/event-stream"
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)