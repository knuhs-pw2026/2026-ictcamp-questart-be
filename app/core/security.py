from datetime import datetime
from datetime import timedelta
from datetime import timezone

import jwt

from app.core.config import settings

ALGORITHM = "HS256"


def create_access_token(
    user_id: str,
):
    payload = {
        "sub": user_id,
        "exp": datetime.now(
            timezone.utc
        ) + timedelta(days=30),
    }

    return jwt.encode(
        payload,
        settings.JWT_SECRET,
        algorithm=ALGORITHM,
    )


def verify_token(
    token: str,
):
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[ALGORITHM],
        )

        return payload

    except jwt.PyJWTError:
        return None