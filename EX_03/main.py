from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middleware import custom_logging_middleware
from routers import auth, resources, users

app = FastAPI(title="Learning Resource Management API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["Authorization", "Content-Type"],
)

app.middleware("http")(custom_logging_middleware)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(resources.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}