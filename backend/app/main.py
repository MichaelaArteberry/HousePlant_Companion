# app/main.py
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.core.deps import get_current_user
from app.routers import auth

app = FastAPI(title="Houseplant Garden API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Public endpoints
app.include_router(auth.router, prefix="/auth", tags=["auth"])

@app.get("/health")
def health():
    return {"ok": True}

# Example of a protected router (later):
# from app.routers import gardens
# app.include_router(gardens.router, prefix="/gardens", tags=["gardens"], dependencies=[Depends(get_current_user)])

# Alternatively, you can make EVERYTHING protected by default by doing:
# app = FastAPI(dependencies=[Depends(get_current_user)])
# and then include_router(auth.router, ... , dependencies=[]) to exempt /auth/*
