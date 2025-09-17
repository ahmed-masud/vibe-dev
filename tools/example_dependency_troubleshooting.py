#!/usr/bin/env python3
"""
Example: Using the Branch Solver for Dependency Compatibility Issues

This demonstrates how to use the branching system when you encounter
version compatibility issues between dependencies.
"""

from branch_solver import BranchSolver
import json


def demonstrate_dependency_troubleshooting():
    """Demonstrate solving the click/typer compatibility issue using branches"""
    
    print("🔧 Dependency Troubleshooting with Branch Solver")
    print("=" * 60)
    
    # Initialize the branch solver for our problem
    solver = BranchSolver("dependency_compatibility_demo")
    
    # Clean up any previous session
    solver.cleanup_session()
    solver = BranchSolver("dependency_compatibility_demo")
    
    print("\n1. Creating multiple solution branches...")
    
    # Branch 1: Conservative approach - downgrade the newer dependency
    solver.create_branch(
        name="downgrade_click",
        description="Downgrade click to last known compatible version",
        commands=[
            'echo "Current versions:"',
            'pip show click typer',
            'echo "Installing compatible click version..."',
            'pip install "click>=8.0.0,<8.2.0"',
            'echo "Testing compatibility:"',
            'python -c "import typer; print(f\"Typer version: {typer.__version__}\")"'
        ],
        rollback_commands=[
            'pip install click==8.2.1'
        ]
    )
    
    # Branch 2: Progressive approach - upgrade the older dependency
    solver.create_branch(
        name="upgrade_typer",
        description="Upgrade typer to latest version that supports newer click",
        commands=[
            'echo "Checking for typer updates..."',
            'pip show typer',
            'echo "Upgrading typer..."',
            'pip install --upgrade typer',
            'echo "Testing compatibility:"',
            'python -c "import typer; print(f\"New typer version: {typer.__version__}\")"'
        ],
        rollback_commands=[
            'pip install typer==0.15.2'
        ]
    )
    
    # Branch 3: Pin both to specific working versions
    solver.create_branch(
        name="pin_both_versions",
        description="Pin both dependencies to known working combination",
        commands=[
            'echo "Installing pinned versions..."',
            'pip install click==8.1.7 typer==0.12.5',
            'echo "Verifying installation:"',
            'pip show click typer'
        ],
        rollback_commands=[
            'pip install click==8.1.8 typer==0.15.2'
        ]
    )
    
    # Branch 4: Alternative library approach
    solver.create_branch(
        name="switch_to_fire",
        description="Replace typer with Google Fire library",
        commands=[
            'echo "Installing alternative CLI library..."',
            'pip install fire',
            'echo "Fire library installed successfully"'
        ],
        rollback_commands=[
            'pip uninstall -y fire'
        ]
    )
    
    print(f"✅ Created {len(solver.branches)} solution branches")
    
    # Show all branches
    print("\n2. Branch Overview:")
    print("-" * 40)
    for name, branch in solver.branches.items():
        print(f"• {name}: {branch.description}")
        print(f"  Commands: {len(branch.commands)}, Rollback: {len(branch.rollback_commands)}")
    
    # Execute all branches in dry-run mode first
    print("\n3. Dry-run execution:")
    print("-" * 40)
    results = solver.execute_all_branches(dry_run=True)
    
    print(f"\n✅ Dry-run completed for {len(results)} branches")
    
    # Get comparison
    print("\n4. Branch Comparison:")
    print("-" * 40)
    comparison = solver.get_comparison()
    
    for name, info in comparison['branches'].items():
        status = "✅" if info.get('success') else "⏳"
        print(f"{status} {name}")
        print(f"   Description: {info['description']}")
        print(f"   Status: {info['status']}")
        if info.get('execution_time'):
            print(f"   Time: {info['execution_time']:.2f}s")
        print()
    
    # Get recommendation
    recommendation = solver.recommend_solution()
    if recommendation:
        print(f"💡 Recommended approach: {recommendation}")
        recommended_branch = solver.branches[recommendation]
        print(f"   Reason: {recommended_branch.description}")
    
    print("\n5. Next Steps:")
    print("-" * 40)
    print("To execute a specific branch:")
    print("  python branch_cli.py execute dependency_compatibility_demo <branch_name>")
    print("\nTo rollback a branch:")
    print("  python branch_cli.py rollback dependency_compatibility_demo <branch_name>")
    print("\nTo get detailed comparison:")
    print("  python branch_cli.py compare dependency_compatibility_demo --format json")
    
    return solver


def demonstrate_git_workflow_issues():
    """Example: Using branches to solve Git workflow conflicts"""
    
    print("\n\n🔀 Git Workflow Issue Resolution")
    print("=" * 60)
    
    solver = BranchSolver("git_merge_conflict")
    solver.cleanup_session()
    solver = BranchSolver("git_merge_conflict") 
    
    # Branch 1: Rebase approach
    solver.create_branch(
        name="rebase_strategy",
        description="Use git rebase to replay commits cleanly",
        commands=[
            'git stash',
            'git checkout main', 
            'git pull origin main',
            'git checkout feature-branch',
            'git rebase main',
            'echo "Resolve conflicts manually if any"',
            'git stash pop'
        ],
        rollback_commands=[
            'git rebase --abort',
            'git checkout feature-branch',
            'git stash pop'
        ]
    )
    
    # Branch 2: Merge approach
    solver.create_branch(
        name="merge_strategy",
        description="Use traditional merge with conflict resolution",
        commands=[
            'git checkout feature-branch',
            'git pull origin main',
            'echo "Resolve conflicts in merge commit"'
        ],
        rollback_commands=[
            'git merge --abort'
        ]
    )
    
    # Branch 3: Cherry-pick approach
    solver.create_branch(
        name="cherry_pick_strategy", 
        description="Cherry-pick specific commits to clean branch",
        commands=[
            'git checkout main',
            'git checkout -b feature-branch-clean',
            'git cherry-pick <commit-hash1>',
            'git cherry-pick <commit-hash2>'
        ],
        rollback_commands=[
            'git checkout feature-branch',
            'git branch -D feature-branch-clean'
        ]
    )
    
    print(f"✅ Created {len(solver.branches)} Git workflow branches")
    
    for name, branch in solver.branches.items():
        print(f"• {name}: {branch.description}")
    
    return solver


if __name__ == "__main__":
    # Demonstrate dependency troubleshooting
    dep_solver = demonstrate_dependency_troubleshooting()
    
    # Demonstrate git workflow resolution  
    git_solver = demonstrate_git_workflow_issues()
    
    print("\n" + "=" * 80)
    print("🎯 SUMMARY")
    print("=" * 80)
    print("The Branch Solver allows you to:")
    print("1. Define multiple solution approaches for complex problems")
    print("2. Execute them in parallel (or dry-run mode)")
    print("3. Compare results and get recommendations")
    print("4. Rollback changes if a branch doesn't work")
    print("5. Save session state for later analysis")
    print("\nThis is especially useful for:")
    print("• Dependency compatibility issues")
    print("• Git workflow problems")
    print("• Configuration conflicts")
    print("• Performance optimization trials")
    print("• Database migration strategies")
