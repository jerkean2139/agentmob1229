from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models import User, Project, Environment, Job
from app.schemas.project import (
    ProjectCreate,
    Project as ProjectSchema,
    EnvironmentCreate,
    Environment as EnvironmentSchema,
    JobCreate,
    Job as JobSchema
)
from app.api.v1.auth import get_current_user
from app.services.github_service import GitHubService
from app.services.prometheus_service import PrometheusService

router = APIRouter()


@router.get("/", response_model=List[ProjectSchema])
async def list_projects(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List all projects for the user's team"""
    result = await db.execute(
        select(Project).where(Project.team_id == current_user.team_id)
    )
    projects = result.scalars().all()
    return projects


@router.post("/", response_model=ProjectSchema, status_code=status.HTTP_201_CREATED)
async def create_project(
    project_data: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new project"""

    # Validate GitHub repo access
    if project_data.github_token:
        github_service = GitHubService(project_data.github_token)
        if not await github_service.validate_repo_access(project_data.github_repo):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot access GitHub repository. Check token and repo name."
            )

    # Create project
    project = Project(
        name=project_data.name,
        github_repo=project_data.github_repo,
        github_token=project_data.github_token,  # TODO: Encrypt this
        team_id=current_user.team_id
    )
    db.add(project)
    await db.commit()
    await db.refresh(project)

    return project


@router.get("/{project_id}", response_model=ProjectSchema)
async def get_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get a specific project"""
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.team_id == current_user.team_id
        )
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    return project


@router.post("/{project_id}/environments", response_model=EnvironmentSchema)
async def create_environment(
    project_id: int,
    env_data: EnvironmentCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Add an environment to a project"""

    # Verify project access
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.team_id == current_user.team_id
        )
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    # Create environment
    environment = Environment(
        name=env_data.name,
        database_url=env_data.database_url,  # TODO: Encrypt this
        database_type=env_data.database_type,
        env_vars=env_data.env_vars,  # TODO: Encrypt this
        project_id=project_id
    )
    db.add(environment)
    await db.commit()
    await db.refresh(environment)

    return environment


@router.post("/{project_id}/jobs", response_model=JobSchema)
async def create_job(
    project_id: int,
    job_data: JobCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new job to fix a bug or implement a feature"""

    # Verify project access
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.team_id == current_user.team_id
        )
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    # Create job
    job = Job(
        project_id=project_id,
        job_type=job_data.job_type,
        issue_number=job_data.issue_number,
        issue_title=job_data.issue_title,
        issue_body=job_data.issue_body,
        status="pending"
    )
    db.add(job)
    await db.commit()
    await db.refresh(job)

    # Queue job for processing (async)
    prometheus_service = PrometheusService()
    await prometheus_service.queue_job(job.id)

    return job


@router.get("/{project_id}/jobs", response_model=List[JobSchema])
async def list_jobs(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List all jobs for a project"""

    # Verify project access
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.team_id == current_user.team_id
        )
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    # Get jobs
    result = await db.execute(
        select(Job).where(Job.project_id == project_id).order_by(Job.created_at.desc())
    )
    jobs = result.scalars().all()

    return jobs


@router.get("/{project_id}/jobs/{job_id}", response_model=JobSchema)
async def get_job(
    project_id: int,
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get a specific job"""

    # Verify project access
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.team_id == current_user.team_id
        )
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    # Get job
    result = await db.execute(
        select(Job).where(
            Job.id == job_id,
            Job.project_id == project_id
        )
    )
    job = result.scalar_one_or_none()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    return job
