from dataclasses import dataclass, field
from uuid import UUID, uuid4

from voqovideo.domain.video_project.model.valobj.project_title import ProjectTitle


@dataclass(frozen=True, slots=True)
class VideoProject:
    id: UUID
    title: ProjectTitle = field(compare=False)

    @classmethod
    def create(cls, title: str) -> "VideoProject":
        return cls(id=uuid4(), title=ProjectTitle(title))
