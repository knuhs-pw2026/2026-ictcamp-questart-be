from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.models.user import User
from app.models.story import Story
from app.models.story_event import StoryEvent
from app.models.quest import Quest

from app.dependencies.current_user import (
    get_current_user,
)

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)

@router.get(
    "/me",
    operation_id="getCurrentUser",
    summary="Get Current User",
    description="""
Returns the currently authenticated user.

Use when:
- Loading profile page
- Checking login state
- Initializing application

Requires:
- Bearer JWT token

Do not use when:
- Accessing another user's profile
"""
)
def get_current_user_info(
    current_user: User = Depends(
        get_current_user
    ),
):
    return {
        "user_id": str(current_user.id),
        "google_id": current_user.google_id,
        "email": current_user.email,
        "display_name": current_user.display_name,
        "profile_image_url": current_user.profile_image_url,
        "level": current_user.level,
        "experience": current_user.experience,
    }

@router.get(
    "/me/progress",
    operation_id="getMyProgress",
    summary="Get My Progress",
    description="""
Returns progression information for
the authenticated user.

Use when:
- Dashboard loads
- AI needs progression information
- Determining reward eligibility
"""
)
def get_my_progress(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    story_count = (
        db.query(Story)
        .filter(
            Story.user_id == current_user.id
        )
        .count()
    )

    completed_quest_count = (
        db.query(Quest)
        .join(Story)
        .filter(
            Story.user_id == current_user.id,
            Quest.status == "completed"
        )
        .count()
    )

    return {
        "user_id": str(current_user.id),
        "level": current_user.level,
        "experience": current_user.experience,
        "story_count": story_count,
        "completed_quest_count": completed_quest_count,
    }

@router.get(
    "/me/context",
    operation_id="getMyContext",
    summary="Get My Context",
    description="""
Returns all information needed by AI
to continue the user's adventure.

Recommended first API call for
Copilot Studio.
"""
)
def get_my_context(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    story = (
        db.query(Story)
        .filter(
            Story.user_id == current_user.id
        )
        .order_by(
            Story.updated_at.desc()
        )
        .first()
    )

    if not story:
        return {
            "active_story_id": None,

            "user": {
                "user_id": str(current_user.id),
                "display_name": current_user.display_name,
                "level": current_user.level,
                "experience": current_user.experience,
            },

            "story": None,
            "active_quests": [],
            "recent_events": [],
        }

    active_quests = (
        db.query(Quest)
        .filter(
            Quest.story_id == story.id,
            Quest.status == "active",
        )
        .all()
    )

    recent_events = (
        db.query(StoryEvent)
        .filter(
            StoryEvent.story_id == story.id
        )
        .order_by(
            StoryEvent.created_at.desc()
        )
        .limit(10)
        .all()
    )

    return {
        "active_story_id": str(story.id),

        "user": {
            "user_id": str(current_user.id),
            "display_name": current_user.display_name,
            "level": current_user.level,
            "experience": current_user.experience,
        },

        "story": {
            "story_id": str(story.id),
            "title": story.title,
            "world_name": story.world_name,
            "summary": story.summary,
            "current_level": story.current_level,
            "total_experience": story.total_experience,
        },

        "active_quests": [
            {
                "quest_id": str(q.id),
                "title": q.title,
                "description": q.description,
                "reward_xp": q.reward_xp,
            }
            for q in active_quests
        ],

        "recent_events": [
            {
                "event_type": e.event_type,
                "title": e.title,
                "description": e.description,
                "created_at": e.created_at.isoformat(),
            }
            for e in recent_events
        ],
    }