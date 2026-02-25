from fastapi import FastAPI
from app.database.connection import engine, Base
from app.routes import auth, clients

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Business API")

app.include_router(auth.router)
app.include_router(clients.router)

@app.get("/")
def root():
    return {"message": "API is running"}
