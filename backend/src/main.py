from fastapi import FastAPI
from .middleware import authentication_middleware
from .api import textbooks

app = FastAPI()

app.middleware("http")(authentication_middleware)
app.include_router(textbooks.router, prefix="/api")

@app.get("/")
def read_root():
    return {"Hello": "World"}
