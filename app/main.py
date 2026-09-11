from fastapi import FastAPI

from app.database.database import Base
from app.database.database import engine

from app.models.user import User
from app.models.story import Story
from app.models.quest import Quest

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