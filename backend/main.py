from fastapi import FastAPI

app = FastAPI(title="Kiro Coding Challenge API")


@app.get("/")
async def root():
    return {"message": "Welcome to Kiro Coding Challenge API"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
