from fastapi import FastAPI

from voqovideo.cases.video_project import VideoProjectCases
from voqovideo.domain.video_project.adapter.repository.video_project import (
    VideoProjectRepository,
)
from voqovideo.infrastructure.adapter.repository.in_memory_video_project import (
    InMemoryVideoProjectRepository,
)
from voqovideo.trigger.http.health import router as health_router
from voqovideo.trigger.http.video_project import build_video_project_router


def create_app(repository: VideoProjectRepository | None = None) -> FastAPI:
    app = FastAPI(title="VoqoVideo API", version="0.1.0")
    if repository is None:
        repository = InMemoryVideoProjectRepository()
    app.include_router(health_router)
    app.include_router(
        build_video_project_router(VideoProjectCases(repository)), prefix="/api/v1"
    )
    return app


app = create_app()
