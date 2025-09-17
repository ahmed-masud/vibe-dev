#!/usr/bin/env python3
"""
CLI wrapper for the BranchSolver
"""

import argparse
import json
import sys
from pathlib import Path
from branch_solver import BranchSolver


def create_branch_cmd(args):
    """Create a new solution branch"""
    solver = BranchSolver(args.problem_name)
    
    commands = args.commands.split(';') if args.commands else []
    rollback_commands = args.rollback_commands.split(';') if args.rollback_commands else []
    
    branch = solver.create_branch(
        name=args.branch_name,
        description=args.description,
        commands=commands,
        rollback_commands=rollback_commands
    )
    
    print(f"✅ Created branch '{args.branch_name}' for problem '{args.problem_name}'")
    print(f"Description: {args.description}")
    print(f"Commands: {len(commands)}")


def execute_branch_cmd(args):
    """Execute a specific branch"""
    solver = BranchSolver(args.problem_name)
    
    if args.branch_name not in solver.branches:
        print(f"❌ Branch '{args.branch_name}' not found")
        sys.exit(1)
    
    print(f"🚀 Executing branch '{args.branch_name}'...")
    result = solver.execute_branch(args.branch_name, dry_run=args.dry_run)
    
    if result.success:
        print(f"✅ Branch '{args.branch_name}' completed successfully!")
        print(f"⏱️  Execution time: {result.execution_time:.2f}s")
        if result.artifacts:
            print(f"📁 Created {len(result.artifacts)} artifacts")
    else:
        print(f"❌ Branch '{args.branch_name}' failed")
        print(f"Error: {result.error}")


def execute_all_cmd(args):
    """Execute all branches"""
    solver = BranchSolver(args.problem_name)
    
    if not solver.branches:
        print(f"❌ No branches found for problem '{args.problem_name}'")
        sys.exit(1)
    
    print(f"🚀 Executing all branches for problem '{args.problem_name}'...")
    results = solver.execute_all_branches(dry_run=args.dry_run)
    
    successful = sum(1 for r in results.values() if r.success)
    total = len(results)
    
    print(f"\n📊 Results: {successful}/{total} branches successful")
    
    if successful > 0:
        recommended = solver.recommend_solution()
        if recommended:
            print(f"💡 Recommended solution: {recommended}")


def compare_cmd(args):
    """Compare all branches"""
    solver = BranchSolver(args.problem_name)
    
    comparison = solver.get_comparison()
    
    if args.format == 'json':
        print(json.dumps(comparison, indent=2))
    else:
        print(f"Problem: {comparison['problem']}")
        print(f"Total branches: {comparison['total_branches']}")
        print(f"Successful: {comparison['successful_branches']}")
        print(f"Failed: {comparison['failed_branches']}")
        print("\nBranches:")
        print("-" * 50)
        
        for name, info in comparison['branches'].items():
            status_icon = "✅" if info['success'] else "❌" if info['success'] is False else "⏳"
            print(f"{status_icon} {name}: {info['description']}")
            print(f"   Status: {info['status']}")
            if info['execution_time']:
                print(f"   Time: {info['execution_time']:.2f}s")
            if info.get('error'):
                print(f"   Error: {info['error']}")
            print()


def rollback_cmd(args):
    """Rollback a branch"""
    solver = BranchSolver(args.problem_name)
    
    if solver.rollback_branch(args.branch_name):
        print(f"🔄 Rolled back branch '{args.branch_name}'")
    else:
        print(f"❌ Failed to rollback branch '{args.branch_name}'")


def list_cmd(args):
    """List all branches"""
    solver = BranchSolver(args.problem_name)
    
    if not solver.branches:
        print(f"No branches found for problem '{args.problem_name}'")
        return
    
    print(f"Branches for problem '{args.problem_name}':")
    print("-" * 50)
    
    for name, branch in solver.branches.items():
        status_icon = {
            'created': '⏳',
            'in_progress': '🔄', 
            'success': '✅',
            'failed': '❌',
            'rolled_back': '🔄'
        }.get(branch.status.value, '❓')
        
        print(f"{status_icon} {name}")
        print(f"   Description: {branch.description}")
        print(f"   Status: {branch.status.value}")
        print(f"   Commands: {len(branch.commands)}")
        if branch.result:
            print(f"   Execution time: {branch.result.execution_time:.2f}s")
        print()


def main():
    parser = argparse.ArgumentParser(
        description="Branch Solver CLI - Explore multiple solution paths in parallel"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Create branch
    create_parser = subparsers.add_parser('create', help='Create a new solution branch')
    create_parser.add_argument('problem_name', help='Name of the problem to solve')
    create_parser.add_argument('branch_name', help='Name of the solution branch')
    create_parser.add_argument('description', help='Description of the solution approach')
    create_parser.add_argument('--commands', help='Semicolon-separated list of commands to execute')
    create_parser.add_argument('--rollback-commands', help='Semicolon-separated list of rollback commands')
    create_parser.set_defaults(func=create_branch_cmd)
    
    # Execute branch
    execute_parser = subparsers.add_parser('execute', help='Execute a specific branch')
    execute_parser.add_argument('problem_name', help='Name of the problem')
    execute_parser.add_argument('branch_name', help='Name of the branch to execute')
    execute_parser.add_argument('--dry-run', action='store_true', help='Show what would be executed without running')
    execute_parser.set_defaults(func=execute_branch_cmd)
    
    # Execute all branches
    execute_all_parser = subparsers.add_parser('execute-all', help='Execute all branches')
    execute_all_parser.add_argument('problem_name', help='Name of the problem')
    execute_all_parser.add_argument('--dry-run', action='store_true', help='Show what would be executed without running')
    execute_all_parser.set_defaults(func=execute_all_cmd)
    
    # Compare branches
    compare_parser = subparsers.add_parser('compare', help='Compare all branches')
    compare_parser.add_argument('problem_name', help='Name of the problem')
    compare_parser.add_argument('--format', choices=['table', 'json'], default='table', help='Output format')
    compare_parser.set_defaults(func=compare_cmd)
    
    # Rollback branch
    rollback_parser = subparsers.add_parser('rollback', help='Rollback a branch')
    rollback_parser.add_argument('problem_name', help='Name of the problem')
    rollback_parser.add_argument('branch_name', help='Name of the branch to rollback')
    rollback_parser.set_defaults(func=rollback_cmd)
    
    # List branches
    list_parser = subparsers.add_parser('list', help='List all branches')
    list_parser.add_argument('problem_name', help='Name of the problem')
    list_parser.set_defaults(func=list_cmd)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == '__main__':
    main()
