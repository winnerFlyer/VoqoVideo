from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from voqovideo.api.dto.video_project import CreateVideoProjectRequest, VideoProjectResponse
from voqovideo.cases.video_project import InvalidVideoProject, VideoProjectCases


def build_video_project_router(cases: VideoProjectCases) -> APIRouter:
    router = APIRouter(prefix="/video-projects", tags=["video projects"])

    @router.post("", status_code=status.HTTP_201_CREATED)
    def create_video_project(request: CreateVideoProjectRequest) -> VideoProjectResponse:
        try:
            project = cases.create(request.title)
        except InvalidVideoProject as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        return VideoProjectResponse(id=project.id, title=project.title)

    @router.get("/{project_id}", responses={404: {"description": "Video project not found"}})
    def get_video_project(project_id: UUID) -> VideoProjectResponse:
        project = cases.get(project_id)
        if project is None:
            raise HTTPException(status_code=404, detail="Video project not found.")
        return VideoProjectResponse(id=project.id, title=project.title)

    return router
