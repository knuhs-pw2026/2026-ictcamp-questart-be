from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.models.quest import Quest
from app.models.user import User
from app.models.story import Story

from app.schemas.quest import QuestResponse
from app.schemas.story import (
    CreateStoryRequest,
    CreateStoryResponse,
    StoryDetailResponse,
    StorySummaryResponse,
)

from app.dependencies.current_user import (
    get_current_user,
)

router = APIRouter(
    prefix="/stories",
    tags=["Stories"],
)


@router.post(
    "",
    operation_id="createStory",
    summary="Create Story",
    description="""
Creates a new story.

Use when:
- User starts a new adventure.
- A new world must be created.
- No active story exists.

Do not use when:
- Completing quests.
- Updating progress.
"""
)
def create_story(
    request: CreateStoryRequest,
    db: Session = Depends(get_db),
):
    user = (
        db.query(User)
        .filter(User.id == request.user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    story = Story(
        user_id=user.id,
        title=request.title,
        world_name=request.world_name,
        summary=request.summary,
        story_data=request.story_data.model_dump(),
    )

    db.add(story)
    db.commit()
    db.refresh(story)

    return CreateStoryResponse(
        success=True,
        story_id=str(story.id),
    )


@router.get(
    "/{story_id}",
    operation_id="getStory",
    summary="Get Story",
    description="""
Returns current story state.

Use when:
- Loading game data.
- AI needs story context.
- User resumes gameplay.
"""
)
def get_story(
    story_id: str,
    db: Session = Depends(get_db),
):
    story = (
        db.query(Story)
        .filter(Story.id == story_id)
        .first()
    )

    if not story:
        raise HTTPException(
            status_code=404,
            detail="Story not found"
        )

    quests = (
        db.query(Quest)
        .filter(
            Quest.story_id == story.id
        )
        .all()
    )

    return StoryDetailResponse(
        story_id=str(story.id),
        user_id=str(story.user_id),
        title=story.title,
        world_name=story.world_name,
        summary=story.summary,
        current_level=story.current_level,
        total_experience=story.total_experience,
        completed_quest_count=story.completed_quest_count,
        story_data=story.story_data,
        quests=[
            QuestResponse(
                quest_id=str(q.id),
                story_id=str(q.story_id),
                title=q.title,
                description=q.description,
                reward_xp=q.reward_xp,
                status=q.status,
            )
            for q in quests
        ],
        created_at=story.created_at.isoformat(),
        updated_at=story.updated_at.isoformat(),
    )

@router.get(
    "/{story_id}/quests",
    operation_id="getStoryQuests",
    summary="Get Story Quests",
    description="""
Returns all quests belonging to a story.
"""
)
def get_story_quests(
    story_id: str,
    db: Session = Depends(get_db),
):
    quests = (
        db.query(Quest)
        .filter(
            Quest.story_id == story_id
        )
        .all()
    )

    return [
        QuestResponse(
            quest_id=str(q.id),
            story_id=str(q.story_id),
            title=q.title,
            description=q.description,
            reward_xp=q.reward_xp,
            status=q.status,
        )
        for q in quests
    ]

@router.get(
    "/me/list",
    operation_id="getMyStories",
    summary="Get My Stories",
    description="""
Returns stories owned by the authenticated user.

Use when:
- Loading story selection page
- Resuming a previous adventure
- Viewing saved worlds
"""
)
def get_my_stories(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    stories = (
        db.query(Story)
        .filter(
            Story.user_id == current_user.id
        )
        .order_by(
            Story.created_at.desc()
        )
        .all()
    )

    return [
        StorySummaryResponse(
            story_id=str(story.id),
            title=story.title,
            world_name=story.world_name,
            current_level=story.current_level,
            total_experience=story.total_experience,
            completed_quest_count=story.completed_quest_count,
            created_at=story.created_at.isoformat(),
        )
        for story in stories
    ]