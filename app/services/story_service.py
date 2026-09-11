from uuid import UUID

from sqlalchemy.orm import Session

from app.models.story import Story


def create_story(
    db: Session,
    story: Story
):
    db.add(story)
    db.commit()
    db.refresh(story)

    return story


def get_story(
    db: Session,
    story_id: UUID
):
    return (
        db.query(Story)
        .filter(Story.id == story_id)
        .first()
    )