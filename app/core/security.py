from datetime import datetime
from datetime import timedelta
from datetime import timezone

import jwt

from app.core.config import settings

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE = timedelta(days=30)


def create_access_token(
    subject: str,
    additional_claims: dict | None = None,
):
    payload = {
        "sub": subject,
        "exp": datetime.now(timezone.utc) + ACCESS_TOKEN_EXPIRE,
        **(additional_claims or {}),
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET,
        algorithm=ALGORITHM,
    )

    return token, int(ACCESS_TOKEN_EXPIRE.total_seconds())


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