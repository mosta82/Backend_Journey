from fastapi import FastAPI

app = FastAPI(title="Backend Journey API")


@app.get("/")
def read_root():
    return {"message": "Welcome to Backend Journey", "status": "ok"}


@app.get("/health")
def health_check():
    return {"healthy": True}