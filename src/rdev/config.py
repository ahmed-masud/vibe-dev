"""Configuration management for rdev"""

from pathlib import Path
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
import yaml


class SubmoduleConfig(BaseModel):
    """Configuration for a single submodule"""
    name: str
    path: str
    type: str = "unknown"
    tech_stack: List[str] = Field(default_factory=list)
    owner: Optional[str] = None
    priority: str = "medium"


class StorageConfig(BaseModel):
    """Storage configuration"""
    external_path: str
    internal_path: str = ".dev-notes"
    source_of_truth: str = "external"
    backup_before_sync: bool = True


class SyncConfig(BaseModel):
    """Sync configuration"""
    direction: str = "bidirectional"
    rules: List[Dict[str, str]] = Field(default_factory=list)
    ignore: List[str] = Field(default_factory=list)
    include: List[str] = Field(default_factory=list)


class GitConfig(BaseModel):
    """Git integration configuration"""
    enable_hooks: bool = True
    conventions: Dict[str, str] = Field(default_factory=dict)
    link_todo_commits: bool = True
    auto_changelog: bool = True


class ProjectConfig(BaseModel):
    """Project configuration model"""
    name: str
    root: str
    description: Optional[str] = None
    repository: Optional[str] = None
    submodules: List[SubmoduleConfig] = Field(default_factory=list)
    storage: StorageConfig
    sync: SyncConfig = Field(default_factory=SyncConfig)
    git: GitConfig = Field(default_factory=GitConfig)


class UserConfig(BaseModel):
    """User-level configuration"""
    name: str
    email: str
    timezone: str = "UTC"


class GlobalConfig(BaseModel):
    """Global configuration model"""
    user: UserConfig
    defaults: Dict[str, Any] = Field(default_factory=dict)
    templates: Dict[str, str] = Field(default_factory=dict)
    integrations: Dict[str, Any] = Field(default_factory=dict)


class Config:
    """Configuration manager"""
    
    def __init__(self, project_root: Optional[Path] = None):
        self.project_root = project_root or Path.cwd()
        self.global_config: Optional[GlobalConfig] = None
        self.project_config: Optional[ProjectConfig] = None
    
    def load_global_config(self) -> GlobalConfig:
        """Load global configuration"""
        config_path = Path.home() / ".config" / "rdev" / "config.yaml"
        if config_path.exists():
            with open(config_path) as f:
                data = yaml.safe_load(f)
                return GlobalConfig(**data)
        return self._default_global_config()
    
    def load_project_config(self) -> Optional[ProjectConfig]:
        """Load project configuration"""
        config_path = self.project_root / ".dev-notes" / "config.yaml"
        if config_path.exists():
            with open(config_path) as f:
                data = yaml.safe_load(f)
                return ProjectConfig(**data)
        return None
    
    def _default_global_config(self) -> GlobalConfig:
        """Create default global configuration"""
        return GlobalConfig(
            user=UserConfig(
                name="Developer",
                email="dev@example.com"
            ),
            defaults={
                "external_notes_path": str(Path.home() / "dev-notes"),
                "editor": "code"
            }
        )
    
    def save_project_config(self, config: ProjectConfig) -> None:
        """Save project configuration"""
        config_path = self.project_root / ".dev-notes" / "config.yaml"
        config_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(config_path, 'w') as f:
            yaml.safe_dump(config.model_dump(), f, default_flow_style=False)
