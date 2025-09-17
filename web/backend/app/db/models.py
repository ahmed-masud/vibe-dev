"""
SQLAlchemy models for VibeDev web interface
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class Project(Base):
    """Project model"""
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    path = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # VDev configuration
    vdev_config_path = Column(String(500), nullable=True)
    external_notes_path = Column(String(500), nullable=True)
    
    # Relationships
    branch_sessions = relationship("BranchSession", back_populates="project")
    notes = relationship("Note", back_populates="project")

class BranchSession(Base):
    """Branch Solver session model"""
    __tablename__ = "branch_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    problem_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="created")  # created, running, completed, failed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Session data
    session_data = Column(JSON, nullable=True)  # Store branch data as JSON
    
    # Relationships
    project = relationship("Project", back_populates="branch_sessions")
    branches = relationship("Branch", back_populates="session")

class Branch(Base):
    """Individual branch within a session"""
    __tablename__ = "branches"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("branch_sessions.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    commands = Column(JSON, nullable=True)  # List of commands
    rollback_commands = Column(JSON, nullable=True)  # List of rollback commands
    status = Column(String(50), default="created")  # created, running, success, failed, rolled_back
    
    # Execution results
    execution_time = Column(Integer, nullable=True)  # Milliseconds
    exit_code = Column(Integer, nullable=True)
    output = Column(Text, nullable=True)
    error_message = Column(Text, nullable=True)
    artifacts = Column(JSON, nullable=True)  # List of created files
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    executed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    session = relationship("BranchSession", back_populates="branches")

class Note(Base):
    """Note model for VDev integration"""
    __tablename__ = "notes"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    title = Column(String(500), nullable=False)
    note_type = Column(String(50), nullable=False)  # daily, feature, bug
    file_path = Column(String(1000), nullable=False)
    content_preview = Column(Text, nullable=True)  # First few lines for preview
    submodule = Column(String(255), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    project = relationship("Project", back_populates="notes")
