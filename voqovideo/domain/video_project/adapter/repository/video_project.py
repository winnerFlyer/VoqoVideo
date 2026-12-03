from typing import Protocol
from uuid import UUID

from voqovideo.domain.video_project.model.aggregate.video_project import VideoProject


class VideoProjectRepository(Protocol):
    def save(self, project: VideoProject) -> None: ...

    def get(self, project_id: UUID) -> VideoProject | None: ...
