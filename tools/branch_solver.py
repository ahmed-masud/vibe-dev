#!/usr/bin/env python3
"""
Branch Solver - A framework for exploring multiple solution paths in parallel
when troubleshooting complex issues.
"""

import json
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional, Any, Callable
from enum import Enum


class BranchStatus(Enum):
    CREATED = "created"
    IN_PROGRESS = "in_progress" 
    SUCCESS = "success"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


@dataclass
class BranchResult:
    """Result of executing a branch solution"""
    success: bool
    output: str
    error: Optional[str] = None
    exit_code: int = 0
    execution_time: float = 0.0
    artifacts: List[str] = None  # List of files/paths created
    
    def __post_init__(self):
        if self.artifacts is None:
            self.artifacts = []


@dataclass
class SolutionBranch:
    """Represents a single solution approach"""
    name: str
    description: str
    commands: List[str]
    status: BranchStatus
    result: Optional[BranchResult] = None
    created_at: float = 0.0
    completed_at: Optional[float] = None
    rollback_commands: List[str] = None
    
    def __post_init__(self):
        if self.created_at == 0.0:
            self.created_at = time.time()
        if self.rollback_commands is None:
            self.rollback_commands = []


class BranchSolver:
    """Manages multiple solution branches for problem-solving"""
    
    def __init__(self, problem_name: str, work_dir: Optional[Path] = None):
        self.problem_name = problem_name
        self.work_dir = work_dir or Path.cwd()
        self.branches: Dict[str, SolutionBranch] = {}
        self.session_file = self.work_dir / f".branch_session_{problem_name}.json"
        self.load_session()
    
    def create_branch(
        self, 
        name: str, 
        description: str, 
        commands: List[str],
        rollback_commands: List[str] = None
    ) -> SolutionBranch:
        """Create a new solution branch"""
        branch = SolutionBranch(
            name=name,
            description=description,
            commands=commands,
            status=BranchStatus.CREATED,
            rollback_commands=rollback_commands or []
        )
        
        self.branches[name] = branch
        self.save_session()
        return branch
    
    def execute_branch(self, branch_name: str, dry_run: bool = False) -> BranchResult:
        """Execute commands in a specific branch"""
        if branch_name not in self.branches:
            raise ValueError(f"Branch '{branch_name}' not found")
        
        branch = self.branches[branch_name]
        branch.status = BranchStatus.IN_PROGRESS
        
        start_time = time.time()
        all_output = []
        artifacts = []
        
        try:
            for i, command in enumerate(branch.commands):
                if dry_run:
                    all_output.append(f"[DRY RUN] Would execute: {command}")
                    continue
                
                print(f"[{branch_name}] Executing step {i+1}/{len(branch.commands)}: {command}")
                
                # Capture file state before command
                pre_files = self._capture_file_state()
                
                # Execute command
                result = subprocess.run(
                    command,
                    shell=True,
                    capture_output=True,
                    text=True,
                    cwd=self.work_dir
                )
                
                # Capture file state after command
                post_files = self._capture_file_state()
                new_files = post_files - pre_files
                artifacts.extend(new_files)
                
                all_output.append(f"Command: {command}")
                all_output.append(f"Exit code: {result.returncode}")
                all_output.append(f"Output: {result.stdout}")
                if result.stderr:
                    all_output.append(f"Error: {result.stderr}")
                
                if result.returncode != 0:
                    raise subprocess.CalledProcessError(result.returncode, command, result.stdout, result.stderr)
            
            # Success
            execution_time = time.time() - start_time
            branch_result = BranchResult(
                success=True,
                output="\n".join(all_output),
                execution_time=execution_time,
                artifacts=list(set(artifacts))
            )
            
            branch.status = BranchStatus.SUCCESS
            branch.result = branch_result
            branch.completed_at = time.time()
            
        except subprocess.CalledProcessError as e:
            execution_time = time.time() - start_time
            branch_result = BranchResult(
                success=False,
                output="\n".join(all_output),
                error=str(e),
                exit_code=e.returncode,
                execution_time=execution_time,
                artifacts=list(set(artifacts))
            )
            
            branch.status = BranchStatus.FAILED
            branch.result = branch_result
            branch.completed_at = time.time()
        
        except Exception as e:
            execution_time = time.time() - start_time
            branch_result = BranchResult(
                success=False,
                output="\n".join(all_output),
                error=str(e),
                execution_time=execution_time,
                artifacts=list(set(artifacts))
            )
            
            branch.status = BranchStatus.FAILED
            branch.result = branch_result
            branch.completed_at = time.time()
        
        self.save_session()
        return branch_result
    
    def execute_all_branches(self, dry_run: bool = False) -> Dict[str, BranchResult]:
        """Execute all branches and return results"""
        results = {}
        
        for branch_name in self.branches:
            if self.branches[branch_name].status in [BranchStatus.CREATED, BranchStatus.FAILED]:
                print(f"\n{'='*50}")
                print(f"Executing branch: {branch_name}")
                print(f"{'='*50}")
                results[branch_name] = self.execute_branch(branch_name, dry_run)
        
        return results
    
    def rollback_branch(self, branch_name: str) -> bool:
        """Rollback changes made by a branch"""
        if branch_name not in self.branches:
            return False
        
        branch = self.branches[branch_name]
        
        if not branch.rollback_commands:
            # Default rollback: remove artifacts
            if branch.result and branch.result.artifacts:
                for artifact in branch.result.artifacts:
                    artifact_path = Path(artifact)
                    if artifact_path.exists():
                        if artifact_path.is_file():
                            artifact_path.unlink()
                        elif artifact_path.is_dir():
                            shutil.rmtree(artifact_path)
                        print(f"Removed: {artifact}")
        else:
            # Execute custom rollback commands
            for cmd in branch.rollback_commands:
                subprocess.run(cmd, shell=True, cwd=self.work_dir)
        
        branch.status = BranchStatus.ROLLED_BACK
        self.save_session()
        return True
    
    def get_comparison(self) -> Dict[str, Any]:
        """Get a comparison of all branches"""
        comparison = {
            "problem": self.problem_name,
            "total_branches": len(self.branches),
            "successful_branches": len([b for b in self.branches.values() if b.status == BranchStatus.SUCCESS]),
            "failed_branches": len([b for b in self.branches.values() if b.status == BranchStatus.FAILED]),
            "branches": {}
        }
        
        for name, branch in self.branches.items():
            branch_info = {
                "description": branch.description,
                "status": branch.status.value,
                "execution_time": branch.result.execution_time if branch.result else None,
                "success": branch.result.success if branch.result else None,
                "artifacts_count": len(branch.result.artifacts) if branch.result else 0
            }
            
            if branch.result and not branch.result.success:
                branch_info["error"] = branch.result.error
            
            comparison["branches"][name] = branch_info
        
        return comparison
    
    def recommend_solution(self) -> Optional[str]:
        """Recommend the best solution branch"""
        successful_branches = [
            (name, branch) for name, branch in self.branches.items() 
            if branch.status == BranchStatus.SUCCESS
        ]
        
        if not successful_branches:
            return None
        
        # Sort by execution time (fastest first)
        successful_branches.sort(key=lambda x: x[1].result.execution_time)
        
        return successful_branches[0][0]
    
    def _capture_file_state(self) -> set:
        """Capture current state of files in work directory"""
        files = set()
        try:
            for root, dirs, filenames in os.walk(self.work_dir):
                for filename in filenames:
                    filepath = os.path.join(root, filename)
                    files.add(filepath)
        except Exception:
            pass  # Ignore errors during file scanning
        
        return files
    
    def save_session(self):
        """Save current session to file"""
        session_data = {
            "problem_name": self.problem_name,
            "work_dir": str(self.work_dir),
            "branches": {}
        }
        
        for name, branch in self.branches.items():
            branch_dict = asdict(branch)
            # Convert enum to string
            branch_dict["status"] = branch.status.value
            session_data["branches"][name] = branch_dict
        
        with open(self.session_file, 'w') as f:
            json.dump(session_data, f, indent=2)
    
    def load_session(self):
        """Load session from file if it exists"""
        if not self.session_file.exists():
            return
        
        try:
            with open(self.session_file, 'r') as f:
                session_data = json.load(f)
            
            for name, branch_dict in session_data.get("branches", {}).items():
                # Convert string back to enum
                branch_dict["status"] = BranchStatus(branch_dict["status"])
                
                # Reconstruct BranchResult if it exists
                if branch_dict.get("result"):
                    result_dict = branch_dict["result"]
                    branch_dict["result"] = BranchResult(**result_dict)
                
                branch = SolutionBranch(**branch_dict)
                self.branches[name] = branch
                
        except Exception as e:
            print(f"Warning: Could not load previous session: {e}")
    
    def cleanup_session(self):
        """Remove session file"""
        if self.session_file.exists():
            self.session_file.unlink()


def example_usage():
    """Example of how to use the BranchSolver"""
    
    # Create a branch solver for dependency issues
    solver = BranchSolver("dependency_compatibility")
    
    # Branch 1: Downgrade problematic dependency
    solver.create_branch(
        name="downgrade_click",
        description="Downgrade click to compatible version",
        commands=[
            'pip install "click>=8.0.0,<8.2.0"',
            'vdev --help'  # Test command
        ],
        rollback_commands=[
            'pip install click==8.2.1'  # Restore original version
        ]
    )
    
    # Branch 2: Upgrade typer
    solver.create_branch(
        name="upgrade_typer", 
        description="Upgrade typer to latest version",
        commands=[
            'pip install --upgrade typer',
            'vdev --help'  # Test command
        ],
        rollback_commands=[
            'pip install typer==0.15.2'  # Restore original version
        ]
    )
    
    # Branch 3: Use alternative CLI library
    solver.create_branch(
        name="switch_to_argparse",
        description="Rewrite CLI using argparse instead of typer",
        commands=[
            'cp src/vdev/cli.py src/vdev/cli.py.bak',
            # Would include commands to rewrite the CLI
        ],
        rollback_commands=[
            'mv src/vdev/cli.py.bak src/vdev/cli.py'
        ]
    )
    
    # Execute all branches
    results = solver.execute_all_branches(dry_run=True)
    
    # Get comparison
    comparison = solver.get_comparison()
    print(json.dumps(comparison, indent=2))
    
    # Get recommendation
    recommended = solver.recommend_solution()
    if recommended:
        print(f"Recommended solution: {recommended}")


if __name__ == "__main__":
    example_usage()
