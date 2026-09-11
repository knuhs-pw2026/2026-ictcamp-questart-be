from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.routers.stories import router as stories_router
from app.routers.quests import router as quests_router


app = FastAPI(
    title="Questart API",
    version="1.0.0",
    description="""
Questart Backend API

Action-based backend for:

- Users
- Stories
- Quests
- Progression
"""
)

origins = [
    "http://localhost:5173",
    "https://questart.devayaan.me"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(stories_router)
app.include_router(quests_router)


@app.get("/")
def health_check():
    return {
        "service": "Questart API",
        "status": "healthy"
    }