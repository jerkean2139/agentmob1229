from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    slug = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    subscription_tier = Column(String, default="free")  # free, pro, enterprise

    users = relationship("User", back_populates="team")
    projects = relationship("Project", back_populates="team")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(String, default="member")  # admin, member, viewer
    team_id = Column(Integer, ForeignKey("teams.id", ondelete="CASCADE"))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    team = relationship("Team", back_populates="users")


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    github_repo = Column(String, nullable=False)  # owner/repo format
    github_token = Column(String)  # Encrypted
    team_id = Column(Integer, ForeignKey("teams.id", ondelete="CASCADE"))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_sync = Column(DateTime, nullable=True)

    team = relationship("Team", back_populates="projects")
    environments = relationship("Environment", back_populates="project")
    jobs = relationship("Job", back_populates="project")


class Environment(Base):
    __tablename__ = "environments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)  # production, staging, development
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    database_url = Column(String)  # Encrypted
    database_type = Column(String)  # postgres, mysql, mongodb, etc.
    env_vars = Column(JSON)  # Other environment variables (encrypted)
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="environments")


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    job_type = Column(String, nullable=False)  # fix_bug, implement_feature, answer_question
    status = Column(String, default="pending")  # pending, running, completed, failed
    issue_number = Column(Integer, nullable=True)
    issue_title = Column(String, nullable=True)
    issue_body = Column(Text, nullable=True)
    result = Column(JSON, nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)

    project = relationship("Project", back_populates="jobs")
    test_results = relationship("TestResult", back_populates="job")


class TestResult(Base):
    __tablename__ = "test_results"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id", ondelete="CASCADE"))
    test_name = Column(String)
    status = Column(String)  # passed, failed, skipped
    output = Column(Text)
    duration = Column(Integer)  # milliseconds
    created_at = Column(DateTime, default=datetime.utcnow)

    job = relationship("Job", back_populates="test_results")
