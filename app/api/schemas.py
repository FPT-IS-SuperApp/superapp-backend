from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class Status(BaseModel):
    status: Literal["ok"]


class Error(BaseModel):
    detail: str


class User(BaseModel):
    id: int
    email: str
    displayName: str
    avatarUrl: str | None
    roles: list[Literal["user", "developer", "reviewer", "admin"]]


class Session(BaseModel):
    accessToken: str
    expiresAt: datetime
    user: User
