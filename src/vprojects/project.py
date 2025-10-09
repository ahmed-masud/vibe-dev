"""Project management and submodule discovery"""

from pathlib import Path
from typing import List, Dict, Optional
import re
from .config import SubmoduleConfig


class Submodule:
    """Represents a discovered submodule"""
    
    def __init__(self, name: str, path: Path, submodule_type: str = "unknown"):
        self.name = name
        self.path = path
        self.type = submodule_type
        self.tech_stack: List[str] = []
        self.owner: Optional[str] = None
        self.priority = "medium"
    
    def detect_tech_stack(self) -> List[str]:
        """Detect technology stack from project files"""
        tech_stack = []
        
        # Check for common files
        if (self.path / "Cargo.toml").exists():
            tech_stack.append("rust")
        if (self.path / "package.json").exists():
            tech_stack.append("javascript")
            # Check for React/TypeScript
            package_json = self.path / "package.json"
            if package_json.exists():
                try:
                    import json
                    with open(package_json) as f:
                        data = json.load(f)
                        deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                        if "react" in deps:
                            tech_stack.append("react")
                        if "typescript" in deps or (self.path / "tsconfig.json").exists():
                            tech_stack.append("typescript")
                except:
                    pass
        
        if (self.path / "requirements.txt").exists() or (self.path / "pyproject.toml").exists():
            tech_stack.append("python")
        
        if (self.path / "go.mod").exists():
            tech_stack.append("go")
        
        self.tech_stack = tech_stack
        return tech_stack
    
    def detect_type(self) -> str:
        """Detect submodule type from name and contents"""
        name_lower = self.name.lower()
        
        if "fe" in name_lower or "frontend" in name_lower or "ui" in name_lower:
            return "frontend"
        elif "be" in name_lower or "backend" in name_lower or "server" in name_lower:
            return "backend"
        elif "api" in name_lower:
            return "api"
        elif "ai" in name_lower or "ml" in name_lower:
            return "ai"
        elif "fs" in name_lower or "storage" in name_lower:
            return "storage"
        elif "test" in name_lower:
            return "test"
        elif "logger" in name_lower or "log" in name_lower:
            return "logging"
        elif "gui" in name_lower:
            return "gui"
        elif "proto" in name_lower:
            return "protocol"
        elif "mw" in name_lower or "middleware" in name_lower:
            return "middleware"
        else:
            return "unknown"


class Project:
    """Represents a project with multiple submodules"""
    
    def __init__(self, root_path: Path):
        self.root_path = root_path
        self.name = root_path.name
        self.submodules: List[Submodule] = []
    
    def discover_submodules(self) -> List[Submodule]:
        """Discover submodules in the project"""
        self.submodules = []
        
        # Look for common patterns
        patterns = [
            self.root_path / "crates",  # Rust workspaces
            self.root_path / "packages",  # Node.js monorepos
            self.root_path / "services",  # Microservices
            self.root_path / "modules",   # Generic modules
            self.root_path / "apps",      # Applications
            self.root_path,               # Direct children
        ]
        
        seen_paths = set()
        
        for pattern_dir in patterns:
            if pattern_dir.exists() and pattern_dir.is_dir():
                for item in pattern_dir.iterdir():
                    if item.is_dir() and item not in seen_paths:
                        # Skip common non-submodule directories
                        if item.name.startswith('.') or item.name in {
                            'target', 'build', 'dist', 'node_modules', '__pycache__'
                        }:
                            continue
                        
                        # Check if it looks like a submodule
                        if self._is_submodule(item):
                            submodule = Submodule(item.name, item)
                            submodule.detect_tech_stack()
                            submodule.type = submodule.detect_type()
                            self.submodules.append(submodule)
                            seen_paths.add(item)
        
        return self.submodules
    
    def _is_submodule(self, path: Path) -> bool:
        """Check if a directory looks like a submodule"""
        # Has project files
        project_files = [
            "Cargo.toml", "package.json", "pyproject.toml", "setup.py",
            "go.mod", "pom.xml", "build.gradle", "CMakeLists.txt"
        ]
        
        for project_file in project_files:
            if (path / project_file).exists():
                return True
        
        # Has source code directory
        src_dirs = ["src", "lib", "app", "main", "source"]
        for src_dir in src_dirs:
            if (path / src_dir).exists() and (path / src_dir).is_dir():
                return True
        
        # Has common development files
        dev_files = ["README.md", "README.rst", "LICENSE", "Makefile", "GNUmakefile"]
        for dev_file in dev_files:
            if (path / dev_file).exists():
                return True
        
        return False
    
    def get_submodule_by_name(self, name: str) -> Optional[Submodule]:
        """Get submodule by name"""
        for submodule in self.submodules:
            if submodule.name == name:
                return submodule
        return None
    
    def to_config_submodules(self) -> List[SubmoduleConfig]:
        """Convert discovered submodules to configuration format"""
        return [
            SubmoduleConfig(
                name=sm.name,
                path=str(sm.path.relative_to(self.root_path)),
                type=sm.type,
                tech_stack=sm.tech_stack,
                owner=sm.owner,
                priority=sm.priority
            )
            for sm in self.submodules
        ]
