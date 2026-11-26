from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

from apps.accounts.enums import Status

class UpdateAccountResponse(BaseModel):
    """Response DTO return after successfully update account"""
    model_config = ConfigDict(frozen=True)

    id: UUID = Field(description="Account ID")
    status: Status = Field(description="Updated account active status")