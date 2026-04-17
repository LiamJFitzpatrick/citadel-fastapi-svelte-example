FROM python:3.11-slim-bookworm

# Install build essentials for llama-cpp
RUN apt-get update && apt-get install -y build-essential

WORKDIR /app

COPY ./requirements.txt ./

# Install FastAPI and Llama-cpp
RUN pip install -r requirements.txt

COPY ./main.py ./

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]