from threading import Lock
from uuid import UUID

from voqovideo.domain.video_project.adapter.repository.video_project import (
    VideoProjectRepository,
)
from voqovideo.domain.video_project.model.aggregate.video_project import VideoProject


class InMemoryVideoProjectRepository(VideoProjectRepository):
    def __init__(self) -> None:
        self._projects: dict[UUID, VideoProject] = {}
        self._lock = Lock()

    def save(self, project: VideoProject) -> None:
        with self._lock:
            self._projects[project.id] = project

    def get(self, project_id: UUID) -> VideoProject | None:
        with self._lock:
            return self._projects.get(project_id)
