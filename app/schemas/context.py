from pydantic import BaseModel


class UserContextResponse(BaseModel):
    user: dict

    story: dict | None

    active_quests: list

    recent_events: list