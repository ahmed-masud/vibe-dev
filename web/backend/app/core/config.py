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
    
    # Server Configuration
    HOST: str = os.getenv("WEB_HOST", "127.0.0.1")
    PORT: int = int(os.getenv("WEB_PORT", "8000"))
    RELOAD: bool = os.getenv("ENVIRONMENT", "development") == "development"
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-super-secret-key-change-in-production")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALGORITHM: str = "HS256"
    
    # Database
    DATABASE_URL: str = "sqlite:///./vibedev.db"
    
    # CORS - Dynamically build allowed origins based on host/port
    @property
    def ALLOWED_ORIGINS(self) -> List[str]:
        """Dynamically generate allowed origins based on host/port configuration"""
        base_origins = [
            "http://localhost:3000",  # React development server
            "http://127.0.0.1:3000",
            "http://localhost:8000",  # Default FastAPI
            "http://127.0.0.1:8000",
        ]
        
        # Add current host configuration
        current_origin = f"http://{self.HOST}:{self.PORT}"
        if current_origin not in base_origins:
            base_origins.append(current_origin)
            
        # Add some common development hosts
        common_hosts = ["0.0.0.0", "192.168.1.100", "192.168.1.200"]
        for host in common_hosts:
            origin = f"http://{host}:{self.PORT}"
            if origin not in base_origins:
                base_origins.append(origin)
                
        return base_origins
    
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
