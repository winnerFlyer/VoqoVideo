from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CreateVideoProjectRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(description="Project title, 1 to 200 characters after trimming.")


class VideoProjectResponse(BaseModel):
    id: UUID
    title: str
