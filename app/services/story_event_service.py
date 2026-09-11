from app.models.story_event import StoryEvent


def create_story_event(
    db,
    *,
    story_id,
    event_type,
    title,
    description,
    event_data=None,
):
    event = StoryEvent(
        story_id=story_id,
        event_type=event_type,
        title=title,
        description=description,
        event_data=event_data or {},
    )

    db.add(event)

    return event