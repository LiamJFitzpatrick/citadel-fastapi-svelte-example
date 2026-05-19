# AI Chat Interface

This application is a simple chat interface that allows you to chat with any OpenAI API compatible chat endpoint. The backend is a FastAPI application that simply routes requests from the /chat endpoint to the requested endpoint. The frontend is a Svelte application that makes requests to the backend based on the selected configuration and stores chat history. 

This application also shows how to bundle a small open-weight model (Qwen3.5-0.8b) into a llama-cpp Docker image. This is just going to use CPU for inference and is not really a recommended way to run an LLM.

## Deployment

Deploy this application on [CitadelHosts.com](https://citadelhosts.com). There is a quick start guide designed specifically for this example application at [https://docs.citadelhosts.com/quick-start/frameworks/fastapi.html](https://docs.citadelhosts.com/quick-start/frameworks/fastapi.html).
