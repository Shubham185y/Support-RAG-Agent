from fastapi import FastAPI

app = FastAPI(title="Fintech Support RAG Agent")


@app.get("/health")
def health_check():
    return {"status": "healthy"}