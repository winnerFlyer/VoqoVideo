from dataclasses import dataclass
from uuid import UUID

from voqovideo.domain.video_project.adapter.repository.video_project import (
    VideoProjectRepository,
)
from voqovideo.domain.video_project.model.aggregate.video_project import VideoProject
from voqovideo.domain.video_project.model.valobj.project_title import InvalidProjectTitle


class InvalidVideoProject(ValueError):
    """The requested project does not satisfy a domain rule."""


@dataclass(frozen=True, slots=True)
class VideoProjectResult:
    id: UUID
    title: str


class VideoProjectCases:
    def __init__(self, repository: VideoProjectRepository) -> None:
        self._repository = repository

    def create(self, title: str) -> VideoProjectResult:
        try:
            project = VideoProject.create(title)
        except InvalidProjectTitle as exc:
            raise InvalidVideoProject(str(exc)) from exc
        self._repository.save(project)
        return VideoProjectResult(id=project.id, title=project.title.value)

    def get(self, project_id: UUID) -> VideoProjectResult | None:
        project = self._repository.get(project_id)
        if project is None:
            return None
        return VideoProjectResult(id=project.id, title=project.title.value)
