from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.models.story import Story
from app.models.story_event import StoryEvent

from app.schemas.story_event import (
    CreateStoryEventRequest,
    StoryEventResponse,
)

router = APIRouter(
    prefix="/story-events",
    tags=["Story Events"],
)

@router.post(
    "",
    operation_id="createStoryEvent",
    summary="Create Story Event",
    description="""
Creates a story timeline event.

Use when:
- Quest completed
- World changed
- Important player action occurred
- AI generated a story outcome
"""
)
def create_story_event(
    request: CreateStoryEventRequest,
    db: Session = Depends(get_db),
):
    story = (
        db.query(Story)
        .filter(
            Story.id == request.story_id
        )
        .first()
    )

    if not story:
        raise HTTPException(
            status_code=404,
            detail="Story not found",
        )

    event = StoryEvent(
        story_id=story.id,
        event_type=request.event_type,
        title=request.title,
        description=request.description,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return StoryEventResponse(
        event_id=str(event.id),
        story_id=str(event.story_id),
        event_type=event.event_type,
        title=event.title,
        description=event.description,
        created_at=event.created_at.isoformat(),
    )

@router.get(
    "/story/{story_id}",
    operation_id="getStoryEvents",
    summary="Get Story Events",
    description="""
Returns the story timeline.

Use when:
- User opens story history
- AI needs context
- Timeline screen loads
"""
)
def get_story_events(
    story_id: str,
    db: Session = Depends(get_db),
):
    events = (
        db.query(StoryEvent)
        .filter(
            StoryEvent.story_id == story_id
        )
        .order_by(
            StoryEvent.created_at.desc()
        )
        .all()
    )

    return {
        "events": [
            {
                "event_id": str(event.id),
                "event_type": event.event_type,
                "title": event.title,
                "description": event.description,
                "created_at": event.created_at.isoformat(),
            }
            for event in events
        ]
    }