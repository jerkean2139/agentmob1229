from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class EnvironmentBase(BaseModel):
    name: str = Field(..., description="Environment name (e.g., production, staging)")
    database_url: Optional[str] = Field(None, description="Database connection string")
    database_type: str = Field(..., description="Database type (postgres, mysql, etc.)")
    env_vars: Optional[dict] = Field(default_factory=dict, description="Environment variables")


class EnvironmentCreate(EnvironmentBase):
    pass


class Environment(EnvironmentBase):
    id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ProjectBase(BaseModel):
    name: str = Field(..., description="Project name")
    github_repo: str = Field(..., description="GitHub repository (owner/repo)")


class ProjectCreate(ProjectBase):
    github_token: Optional[str] = Field(None, description="GitHub personal access token")


class Project(ProjectBase):
    id: int
    team_id: int
    is_active: bool
    created_at: datetime
    last_sync: Optional[datetime]
    environments: List[Environment] = []

    class Config:
        from_attributes = True


class JobCreate(BaseModel):
    job_type: str = Field(..., description="Job type: fix_bug, implement_feature, answer_question")
    issue_number: Optional[int] = Field(None, description="GitHub issue number")
    issue_title: Optional[str] = Field(None, description="Issue title")
    issue_body: Optional[str] = Field(None, description="Issue description")


class Job(BaseModel):
    id: int
    project_id: int
    job_type: str
    status: str
    issue_number: Optional[int]
    issue_title: Optional[str]
    issue_body: Optional[str]
    result: Optional[dict]
    error_message: Optional[str]
    created_at: datetime
    started_at: Optional[datetime]
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True
