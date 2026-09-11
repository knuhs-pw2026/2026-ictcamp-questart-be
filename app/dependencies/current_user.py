from uuid import UUID

from fastapi import Depends
from fastapi import Header
from fastapi import HTTPException

from fastapi.security import HTTPAuthorizationCredentials
from fastapi.security import HTTPBearer

from sqlalchemy.orm import Session

from app.core.security import verify_token
from app.database.dependencies import get_db
from app.models.user import User


bearer_scheme = HTTPBearer(
    auto_error=False,
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    ),
    x_questart_user_token: str | None = Header(
        default=None,
        alias="X-Questart-User-Token",
    ),
    db: Session = Depends(get_db),
) -> User:
    token = None

    if credentials:
        token = credentials.credentials

    elif x_questart_user_token:
        token = (
            x_questart_user_token
            .removeprefix("Bearer ")
            .strip()
        )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Authentication token is required",
        )

    payload = verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
        )

    user_id = payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Token subject is missing",
        )

    try:
        parsed_user_id = UUID(user_id)
    except ValueError as exc:
        raise HTTPException(
            status_code=401,
            detail="Invalid user identifier in token",
        ) from exc

    user = (
        db.query(User)
        .filter(User.id == parsed_user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found",
        )

    return user