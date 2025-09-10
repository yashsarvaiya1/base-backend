from fastapi import FastAPI

app = FastAPI(title = "Base Backend")

@app.get("/")
async def read_root():
    return {"message": "Hello, FastAPI with CLI!"}
