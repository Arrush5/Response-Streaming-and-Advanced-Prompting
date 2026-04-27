# Day 8: Response Streaming & Advanced Prompting

This repository focuses on integrating Large Language Models (LLMs) with Python. The project demonstrates a real-time streaming API built with FastAPI and scripts exploring prompt engineering techniques.

## Project Structure
* `streaming_api.py`: FastAPI application containing the streaming endpoint.
* `advanced_prompts.py`: Python script demonstrating different prompting techniques.
* `requirements.txt`: Required Python packages (`fastapi`, `uvicorn`, `google-genai`, `pydantic`).

## 🚀 Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Arrush5/Response-Streaming-and-Advanced-Prompting.git
   cd Response-Streaming-and-Advanced-Prompting
   ```
2. **Install dependencies:**
```bash
pip install fastapi uvicorn google-genai pydantic
```
3. **Set your Environment Variable:**
client = genai.Client(api_key=g_key)

## Task Deliverables

### Task 1: Implement real-time streaming app
The application features a /stream-response endpoint that establishes a connection with the Gemini 2.5 Flash model and yields generated text chunks back to the client via Server-Sent Events (SSE).

1. **Run the Server**
```bash
uvicorn main:app --reload
```
2. **Endpoint**
POST http://127.0.0.1:8000/stream-response

3. **Payload Example**
```json
{
  "prompt": "Write a short story about a robot."
}
```

### Task 2: Experiment with advanced prompts
The advanced_prompts.py script executes specific techniques to effectively guide the LLM's output and reasoning capabilities.
- Chain-of-Thought Prompting: Forces the model to articulate its reasoning process step-by-step before delivering a final answer, which is highly effective for reducing logical errors in complex queries.
- Few-shot Prompting: Provides the model with a few examples of the desired input-output format within the prompt itself to standardize responses and enforce a specific structure.

**Run the Script**
```bash
python advanced_prompts.py
```
