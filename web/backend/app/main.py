"""
VibeDev Web Interface - FastAPI Backend
Comprehensive web interface for managing and testing projects with Branch Solver and vdev systems.
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
from pathlib import Path

from .core.config import settings
from .core.security import verify_token
from .api import projects, branches, notes, auth
from .db.database import engine
from .db import models

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="VibeDev Web Interface",
    description="Comprehensive web interface for managing and testing projects with Branch Solver and vdev systems",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Security
security = HTTPBearer()

# CORS middleware for React frontend - using dynamic origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,  # Fixed: use CORS_ORIGINS instead of ALLOWED_ORIGINS
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routes
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projects"])
app.include_router(branches.router, prefix="/api/branches", tags=["Branch Solver"])
app.include_router(notes.router, prefix="/api/notes", tags=["Notes"])

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "VibeDev Web Interface API",
        "version": "1.0.0",
        "host": settings.WEB_HOST,  # Fixed: use WEB_HOST instead of HOST
        "port": settings.WEB_PORT,  # Fixed: use WEB_PORT instead of PORT
        "docs": "/api/docs",
        "features": [
            "Project Management",
            "Branch Solver Integration",
            "Note System Management", 
            "User Authentication",
            "Real-time Testing"
        ]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy", 
        "service": "vibedev-api",
        "host": settings.WEB_HOST,  # Fixed: use WEB_HOST
        "port": settings.WEB_PORT,  # Fixed: use WEB_PORT
        "environment": settings.ENVIRONMENT
    }

@app.get("/api/info")
async def api_info():
    """API information and capabilities"""
    return {
        "api_version": "1.0.0",
        "server": {
            "host": settings.WEB_HOST,  # Fixed: use WEB_HOST
            "port": settings.WEB_PORT,  # Fixed: use WEB_PORT
            "reload": True  # Fixed: removed non-existent RELOAD setting
        },
        "features": {
            "authentication": True,
            "project_management": True,
            "branch_solver": True,
            "note_system": True,
            "real_time_testing": True
        },
        "endpoints": {
            "auth": "/api/auth",
            "projects": "/api/projects", 
            "branches": "/api/branches",
            "notes": "/api/notes"
        },
        "cors_origins": settings.CORS_ORIGINS  # Fixed: use CORS_ORIGINS
    }

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",  # Fixed: use correct module path
        host=settings.WEB_HOST,  # Fixed: use WEB_HOST
        port=settings.WEB_PORT,  # Fixed: use WEB_PORT
        reload=True
    )
