from fastapi import FastAPI
from app.database import engine, Base
from app.models import Product
from app.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CodeVector Product Browser API"
)

app.include_router(router)

@app.get("/")
def root():
    return {
        "message": "CodeVector Backend Task Running"
    }