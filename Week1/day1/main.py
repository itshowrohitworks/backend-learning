from fastapi import FastAPI

app = FastAPI(
    title="Backend Learning API",
    description="Learning backend engineering with FastAPI and PostgreSQL.",
    version="0.1.0"
)

@app.get("/") 
async def home() -> dict[str,str]:
    return {"message":"Welcome to backend learning"}