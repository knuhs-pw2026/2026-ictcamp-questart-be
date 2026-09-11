from pydantic import BaseModel
from pydantic import Field


class GoogleLoginRequest(BaseModel):
    id_token: str = Field(
        description="Google ID Token"
    )


class LoginResponse(BaseModel):
    access_token: str

    user_id: str

    display_name: str