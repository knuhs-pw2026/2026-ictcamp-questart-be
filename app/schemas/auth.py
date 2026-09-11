from pydantic import BaseModel, ConfigDict


class GuestLoginRequest(BaseModel):
    display_name: str | None = None


class GuestUserResponse(BaseModel):
    id: str
    display_name: str
    is_guest: bool
    onboarding_completed: bool

    model_config = ConfigDict(
        from_attributes=True,
    )


class GuestLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    is_new_user: bool = True
    user: GuestUserResponse