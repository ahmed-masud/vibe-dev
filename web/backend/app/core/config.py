"""
Configuration management for VibeDev Web Interface
"""

from pydantic_settings import BaseSettings
from typing import List, Optional
import os
from pathlib import Path

class Settings(BaseSettings):
    """Application settings"""
    
    # API Configuration
    API_V1_STR: str = "/api"
    PROJECT_NAME: str = "VibeDev Web Interface"
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-super-secret-key-change-in-production")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALGORITHM: str = "HS256"
    
    # Database
    DATABASE_URL: str = "sqlite:///./vibedev.db"
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",  # React development server
        "http://localhost:8000",  # FastAPI server
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000"
    ]
    
    # File System
    PROJECTS_ROOT: str = os.getenv("PROJECTS_ROOT", "/home/masud/projects")
    DEV_NOTES_ROOT: str = os.getenv("DEV_NOTES_ROOT", "/home/masud/dev-notes")
    
    # Branch Solver
    BRANCH_SOLVER_TIMEOUT: int = 300  # 5 minutes
    MAX_CONCURRENT_BRANCHES: int = 10
    
    # VDev Integration
    VDEV_TEMPLATE_DIR: str = "templates/notes"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
