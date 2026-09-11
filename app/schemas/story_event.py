from pydantic import BaseModel
from pydantic import Field


class CreateStoryEventRequest(BaseModel):
    story_id: str

    event_type: str = Field(
        description="quest_completed, world_growth 등"
    )

    title: str

    description: str


class StoryEventResponse(BaseModel):
    event_id: str

    story_id: str

    event_type: str

    title: str

    description: str

    created_at: str