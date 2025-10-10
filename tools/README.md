# Branch Solver - Multi-Path Problem Resolution Framework

A powerful framework for exploring multiple solution paths in parallel when troubleshooting complex issues like dependency conflicts, version compatibility problems, or configuration challenges.

## Overview

Instead of trying solutions sequentially and potentially getting stuck, the Branch Solver allows you to:

1. **Define multiple approaches** - Create different solution branches for the same problem
2. **Execute safely** - Run in dry-run mode first, with automatic rollback capabilities  
3. **Compare results** - Get detailed comparisons and recommendations
4. **Track progress** - Session persistence allows resuming work later
5. **Learn from failures** - Failed branches provide valuable debugging information

## Use Cases

- **Dependency compatibility issues** (like click/typer version conflicts)
- **Git workflow conflicts** (rebase vs merge vs cherry-pick strategies)
- **Database migration strategies** (different approaches to schema changes)
- **Performance optimization trials** (comparing different caching strategies)
- **Configuration troubleshooting** (different ways to resolve config conflicts)

## Quick Start

### 1. Create Solution Branches

```bash
# Create branches for different approaches to solve a problem
python branch_cli.py create my_problem approach1 "First solution attempt" \
  --commands "command1; command2; command3" \
  --rollback-commands "undo_command1; undo_command2"

python branch_cli.py create my_problem approach2 "Second solution attempt" \
  --commands "different_command1; different_command2"
```

### 2. List All Branches

```bash
python branch_cli.py list my_problem
```

### 3. Execute Branches (Dry Run First)

```bash
# Safe dry-run to see what would happen
python branch_cli.py execute-all my_problem --dry-run

# Execute a specific branch
python branch_cli.py execute my_problem approach1

# Or execute all branches
python branch_cli.py execute-all my_problem
```

### 4. Compare Results

```bash
# Human-readable comparison
python branch_cli.py compare my_problem

# JSON format for programmatic use
python branch_cli.py compare my_problem --format json
```

### 5. Rollback if Needed

```bash
python branch_cli.py rollback my_problem approach1
```

## Real-World Example: Dependency Conflicts

Let's say you encounter a `TypeError` due to incompatible versions of `click` and `typer`:

```python
from branch_solver import BranchSolver

# Initialize solver for the problem
solver = BranchSolver("click_typer_compatibility")

# Branch 1: Conservative - downgrade newer dependency
solver.create_branch(
    name="downgrade_click",
    description="Downgrade click to compatible version",
    commands=[
        'pip install "click>=8.0.0,<8.2.0"',
        'vdev --help'  # Test command
    ],
    rollback_commands=['pip install click==8.2.1']
)

# Branch 2: Progressive - upgrade older dependency  
solver.create_branch(
    name="upgrade_typer",
    description="Upgrade typer to latest version", 
    commands=[
        'pip install --upgrade typer',
        'vdev --help'  # Test command
    ],
    rollback_commands=['pip install typer==0.15.2']
)

# Branch 3: Pin both to known working versions
solver.create_branch(
    name="pin_versions",
    description="Pin both to known working combination",
    commands=['pip install click==8.1.7 typer==0.12.5'],
    rollback_commands=['pip install click==8.1.8 typer==0.15.2']
)

# Execute all branches and get recommendation
results = solver.execute_all_branches(dry_run=True)
recommendation = solver.recommend_solution()
print(f"Recommended approach: {recommendation}")
```

## Advanced Features

### Session Persistence

Branches are automatically saved to `.branch_session_<problem_name>.json` files, allowing you to resume work later:

```python
# Sessions automatically persist
solver = BranchSolver("my_problem")  # Loads existing session if available
```

### Artifact Tracking

The system tracks files created/modified by each branch for better rollback:

```python
branch.result.artifacts  # List of files created by the branch
```

### Execution Timing

Compare execution times to find the fastest solution:

```python
comparison = solver.get_comparison()
for name, info in comparison['branches'].items():
    print(f"{name}: {info['execution_time']:.2f}s")
```

### Custom Rollback Logic

Define specific rollback commands for complex scenarios:

```python
solver.create_branch(
    name="database_migration",
    description="Migrate to new schema",
    commands=['python migrate.py --forward'],
    rollback_commands=['python migrate.py --backward']
)
```

## Files

- **`branch_solver.py`** - Core framework implementation
- **`branch_cli.py`** - Command-line interface
- **`example_dependency_troubleshooting.py`** - Comprehensive examples
- **Session files** - `.branch_session_*.json` (auto-created)

## CLI Commands

```bash
# Create a new branch
branch_cli.py create <problem> <branch_name> "<description>" [--commands "cmd1;cmd2"] [--rollback-commands "undo1;undo2"]

# Execute branches
branch_cli.py execute <problem> <branch_name> [--dry-run]
branch_cli.py execute-all <problem> [--dry-run]  

# Analyze results
branch_cli.py list <problem>
branch_cli.py compare <problem> [--format json|table]

# Cleanup
branch_cli.py rollback <problem> <branch_name>
```

## Best Practices

1. **Always start with dry-run** - Use `--dry-run` to preview what will happen
2. **Define rollback commands** - Especially for destructive operations
3. **Use descriptive names** - Make branch purposes clear
4. **Test commands are essential** - Include validation commands in each branch
5. **Session management** - Clean up old sessions periodically

## Integration with Development Workflow

This branching approach works well with:

- **CI/CD pipelines** - Test multiple deployment strategies
- **Code reviews** - Compare different implementation approaches  
- **DevOps troubleshooting** - Try multiple fixes for infrastructure issues
- **Database operations** - Test migration strategies safely
- **Dependency management** - Resolve version conflicts systematically

## Benefits

- **Reduced risk** - Rollback capabilities minimize damage from failed attempts
- **Faster resolution** - Parallel exploration of solutions saves time
- **Better decisions** - Data-driven recommendations based on actual results
- **Learning** - Failed branches provide insights for future troubleshooting
- **Documentation** - Session files serve as troubleshooting history

---

*This framework was developed to solve real-world dependency compatibility issues and has been tested with Python package management, Git workflows, and system configuration problems.*

## 🧹 Session File Management

### Temporary Files
Branch Solver creates temporary session files during operation:
- **`.branch_session_<problem_name>.json`** - Session state and results
- These files are automatically created and managed
- **Not tracked in Git** - added to `.gitignore`

### Cleanup
```bash
make branch-clean    # Remove all session files
```

### Why Session Files Are Not Tracked
- **Temporary nature**: Created during problem-solving, deleted after
- **User-specific**: Contains local execution results and timing
- **Machine-specific**: File paths and environment details
- **Clutter prevention**: Would pollute Git history with working data

Similar to build artifacts, cache files, or IDE settings - these are working files, not source code.
