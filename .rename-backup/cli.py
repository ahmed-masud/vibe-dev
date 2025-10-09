#!/usr/bin/env python3
"""
VDev CLI - Development workflow management system
"""

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Optional, List
from pathlib import Path
import sys

from .config import Config, ProjectConfig, StorageConfig
from .project import Project
import datetime
import os
from jinja2 import Environment, FileSystemLoader

app = typer.Typer(
    name="vdev",
    help="Development workflow management system for multi-submodule projects",
    add_completion=False,
    rich_markup_mode="rich"
)

console = Console()

@app.command()
def init(
    project_root: Optional[Path] = typer.Option(
        None,
        "--project-root",
        help="Project root directory (default: current directory)"
    ),
    force: bool = typer.Option(
        False,
        "--force",
        help="Force initialization even if .dev-notes exists"
    ),
    external_path: Optional[str] = typer.Option(
        None,
        "--external-path",
        help="Path to external notes directory (default: ~/dev-notes/<project-name>)"
    )
):
    """Initialize dev-notes system in a project"""
    if project_root is None:
        project_root = Path.cwd()
    
    # Resolve to absolute path
    project_root = project_root.resolve()
    
    console.print(f"[green]🚀 Initializing vdev system in:[/green] {project_root}")
    
    # Check if already initialized
    dev_notes_path = project_root / ".dev-notes"
    config_path = dev_notes_path / "config.yaml"
    
    if config_path.exists() and not force:
        console.print("[yellow]⚠️  Project already initialized. Use --force to reinitialize.[/yellow]")
        return
    
    try:
        # Create project instance and discover submodules
        project = Project(project_root)
        submodules = project.discover_submodules()
        
        console.print(f"[blue]📁 Found {len(submodules)} submodules[/blue]")
        
        # Show discovered submodules
        if submodules:
            table = Table(title="Discovered Submodules")
            table.add_column("Name", style="cyan")
            table.add_column("Path", style="white")
            table.add_column("Type", style="yellow")
            table.add_column("Tech Stack", style="green")
            
            for sm in submodules:
                tech_stack_str = ", ".join(sm.tech_stack) if sm.tech_stack else "unknown"
                table.add_row(sm.name, str(sm.path.relative_to(project_root)), sm.type, tech_stack_str)
            
            console.print(table)
        
        # Set up external path
        if external_path is None:
            external_path = str(Path.home() / "dev-notes" / project_root.name)
        
        # Create project configuration
        config = ProjectConfig(
            name=project_root.name,
            root=str(project_root),
            description=f"Development notes for {project_root.name}",
            submodules=project.to_config_submodules(),
            storage=StorageConfig(
                external_path=external_path,
                internal_path=".dev-notes"
            )
        )
        
        # Create .dev-notes directory
        dev_notes_path.mkdir(exist_ok=True)
        
        # Save configuration
        config_manager = Config(project_root)
        config_manager.save_project_config(config)
        
        # Create external notes directory
        external_notes_path = Path(external_path)
        external_notes_path.mkdir(parents=True, exist_ok=True)
        
        # Create basic structure
        (external_notes_path / "daily").mkdir(exist_ok=True)
        (external_notes_path / "features").mkdir(exist_ok=True)
        (external_notes_path / "bugs").mkdir(exist_ok=True)
        
        # Create submodule directories in external notes
        for sm in submodules:
            sm_path = external_notes_path / sm.name
            sm_path.mkdir(exist_ok=True)
            (sm_path / "README.md").touch(exist_ok=True)
            (sm_path / "TODO.md").touch(exist_ok=True)
        
        console.print(f"[green]✅ Successfully initialized vdev system![/green]")
        console.print(f"[blue]📝 Configuration:[/blue] {config_path}")
        console.print(f"[blue]📁 External notes:[/blue] {external_path}")
        console.print(f"[blue]🔧 Submodules configured:[/blue] {len(submodules)}")
        
        # Show next steps
        console.print(Panel(
            """[bold]Next steps:[/bold]
            
1. Review generated configuration: [cyan]vdev doctor[/cyan]
2. Generate note templates: [cyan]vdev generate-notes --all[/cyan]
3. Check project status: [cyan]vdev status[/cyan]
4. Create your first note: [cyan]vdev create-note daily[/cyan]
            """,
            title="Getting Started",
            expand=False
        ))
        
    except Exception as e:
        console.print(f"[red]❌ Initialization failed: {e}[/red]")
        sys.exit(1)

@app.command()
def generate_notes(
    all_submodules: bool = typer.Option(
        False,
        "--all",
        help="Generate notes for all discovered submodules"
    ),
    submodule: Optional[str] = typer.Option(
        None,
        "--submodule",
        help="Generate notes for specific submodule"
    ),
    template_type: str = typer.Option(
        "default",
        "--template",
        help="Template type to use"
    ),
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        help="Show what would be generated without creating files"
    )
):
    """Generate note structure from templates"""
    console.print("[green]📝 Generating notes...[/green]")
    
    # Load project config
    config_manager = Config()
    project_config = config_manager.load_project_config()
    
    if not project_config:
        console.print("[red]❌ No vdev configuration found. Run 'vdev init' first.[/red]")
        return
    
    if dry_run:
        console.print("[yellow]🔍 Dry run mode - no files will be created[/yellow]")
    
    external_path = Path(project_config.storage.external_path)
    
    if all_submodules:
        console.print(f"[blue]📁 Generating notes for {len(project_config.submodules)} submodules[/blue]")
        
        for sm_config in project_config.submodules:
            sm_notes_path = external_path / sm_config.name
            
            if not dry_run:
                sm_notes_path.mkdir(exist_ok=True)
                
                # Create README.md
                readme_path = sm_notes_path / "README.md"
                if not readme_path.exists():
                    readme_content = f"""# {sm_config.name}

**Type:** {sm_config.type}  
**Tech Stack:** {', '.join(sm_config.tech_stack) if sm_config.tech_stack else 'Unknown'}  
**Priority:** {sm_config.priority}

## Overview

Development notes for the {sm_config.name} submodule.

## Current Status

- [ ] Initial setup
- [ ] Documentation
- [ ] Testing

## Notes

"""
                    readme_path.write_text(readme_content)
                
                # Create TODO.md
                todo_path = sm_notes_path / "TODO.md"
                if not todo_path.exists():
                    todo_content = f"""# TODO - {sm_config.name}

## High Priority
- [ ] 

## Medium Priority
- [ ] 

## Low Priority
- [ ] 

## Completed
- [x] Project setup

---
*Generated by vdev on {__import__('datetime').datetime.now().strftime('%Y-%m-%d')}*
"""
                    todo_path.write_text(todo_content)
            
            console.print(f"[green]  ✅ {sm_config.name}[/green] → {sm_notes_path}")
    
    elif submodule:
        # Generate for specific submodule
        sm_config = None
        for sm in project_config.submodules:
            if sm.name == submodule:
                sm_config = sm
                break
        
        if not sm_config:
            console.print(f"[red]❌ Submodule '{submodule}' not found[/red]")
            return
        
        console.print(f"[blue]📝 Generating notes for submodule: {submodule}[/blue]")
        # Implementation similar to all_submodules but for single submodule
        
    else:
        console.print("[yellow]⚠️  Specify --all or --submodule <name>[/yellow]")

@app.command()
def create_note(
    note_type: str = typer.Argument(help="Type of note (daily, feature, bug)"),
    submodule: Optional[str] = typer.Option(
        None,
        "--submodule",
        help="Submodule name"
    ),
    title: Optional[str] = typer.Option(
        None,
        "--title",
        help="Note title"
    )
):
    """Create a new development note"""
    console.print(f"[green]📝 Creating {note_type} note[/green]")
    
    # Load project config
    config_manager = Config()
    project_config = config_manager.load_project_config()
    
    if not project_config:
        console.print("[red]❌ No vdev configuration found. Run 'vdev init' first.[/red]")
        return
    
    if submodule:
        console.print(f"[blue]Submodule:[/blue] {submodule}")
    if title:
        console.print(f"[blue]Title:[/blue] {title}")
    
    try:
        # Enhanced note creation with templates
        note_path, content = create_note_enhanced(note_type, project_config, submodule, title)
        
        console.print(f"[green]✅ Note created successfully![/green]")
        console.print(f"[blue]📄 File:[/blue] {note_path}")
        console.print(f"[blue]📏 Size:[/blue] {len(content)} characters")
        
        # Show preview of content (first 3 lines)
        preview_lines = content.split('\n')[:3]
        console.print("[blue]📖 Preview:[/blue]")
        for line in preview_lines:
            console.print(f"   {line}")
        
    except FileNotFoundError as e:
        console.print(f"[red]❌ Template error: {e}[/red]")
        console.print("[yellow]💡 Make sure template files exist in templates/notes/[/yellow]")
        return
    except Exception as e:
        console.print(f"[red]❌ Failed to create note: {e}[/red]")
        return

def create_note_enhanced(note_type, project_config, submodule=None, title=None):
    """Enhanced create_note implementation with template support"""
    
    # Get current date and time
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    # Get external notes path
    external_path = Path(project_config.storage.external_path)
    
    # Template directory
    template_dir = Path("templates/notes")
    if not template_dir.exists():
        raise FileNotFoundError(f"Template directory not found: {template_dir}")
    
    # Template file path
    template_file = template_dir / f"{note_type}.md"
    if not template_file.exists():
        raise FileNotFoundError(f"Template not found: {template_file}")
    
    # Set up Jinja2 environment
    env = Environment(loader=FileSystemLoader("templates/notes"))
    template = env.get_template(f"{note_type}.md")
    
    # Template variables
    template_vars = {
        'title': title,
        'date': date_str,
        'time': time_str,
        'submodule': submodule,
        'datetime': now
    }
    
    # Render template
    content = template.render(**template_vars)
    
    # Determine output directory
    note_dir = external_path / note_type
    note_dir.mkdir(exist_ok=True)
    
    # Generate filename
    if note_type == "daily":
        filename = f"{date_str}-{title.lower().replace(' ', '-')}.md" if title else f"{date_str}-daily-log.md"
    elif note_type == "feature":
        filename = f"{title.lower().replace(' ', '-')}.md" if title else f"new-feature-{date_str}.md"
    elif note_type == "bug":
        filename = f"{date_str}-{title.lower().replace(' ', '-')}.md" if title else f"{date_str}-bug-report.md"
    else:
        filename = f"{note_type}-{date_str}.md"
    
    # Write note file
    note_path = note_dir / filename
    note_path.write_text(content)
    
    return note_path, content

@app.command()
def sync(
    direction: str = typer.Option(
        "bidirectional",
        "--direction",
        help="Sync direction: notes-to-code, code-to-notes, bidirectional"
    ),
    submodule: Optional[str] = typer.Option(
        None,
        "--submodule",
        help="Sync specific submodule only"
    ),
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        help="Show changes without applying them"
    )
):
    """Synchronize notes with project files"""
    console.print(f"[green]🔄 Syncing ({direction})[/green]")
    
    if dry_run:
        console.print("[yellow]🔍 Dry run mode - no changes will be applied[/yellow]")
    
    if submodule:
        console.print(f"[blue]Submodule:[/blue] {submodule}")
    
    # TODO: Implement sync logic
    console.print("[yellow]⚠️  Sync implementation pending[/yellow]")

@app.command()
def todo(
    action: str = typer.Argument(help="Action: add, complete, list, aggregate"),
    submodule: Optional[str] = typer.Option(
        None,
        "--submodule",
        help="Submodule name"
    ),
    priority: Optional[str] = typer.Option(
        None,
        "--priority",
        help="Priority filter: HIGH, MED, LOW"
    )
):
    """Manage TODOs across submodules"""
    console.print(f"[green]📋 TODO {action}[/green]")
    
    if action == "list" or action == "aggregate":
        # Show example TODO table
        table = Table(title="TODOs")
        table.add_column("ID", style="cyan")
        table.add_column("Submodule", style="magenta")
        table.add_column("Priority", style="yellow")
        table.add_column("Description", style="white")
        table.add_column("Status", style="green")
        
        # Example data
        table.add_row("FE-001", "resiliate-fe", "HIGH", "Fix navigation active state", "✅ Complete")
        table.add_row("AI-003", "cefs-ai", "MED", "Implement new ML model", "🔄 In Progress")
        table.add_row("FS-002", "cefs-fs", "HIGH", "Fix memory leak", "📋 Open")
        
        console.print(table)
    
    # TODO: Implement TODO management logic
    if action != "list" and action != "aggregate":
        console.print("[yellow]⚠️  TODO management implementation pending[/yellow]")

@app.command()
def status(
    submodule: Optional[str] = typer.Option(
        None,
        "--submodule", 
        help="Show status for specific submodule"
    ),
    format_type: str = typer.Option(
        "table",
        "--format",
        help="Output format: table, json, markdown"
    )
):
    """Show sync status and project health"""
    console.print("[green]📊 Project Status[/green]")
    
    # Load project config
    config_manager = Config()
    project_config = config_manager.load_project_config()
    
    if not project_config:
        console.print("[red]❌ No vdev configuration found. Run 'vdev init' first.[/red]")
        return
    
    if format_type == "table":
        table = Table(title=f"Status for {project_config.name}")
        table.add_column("Submodule", style="cyan")
        table.add_column("Notes", style="green")
        table.add_column("Sync", style="yellow")
        table.add_column("TODOs", style="magenta")
        table.add_column("Last Updated", style="white")
        
        # Check actual submodule status
        external_path = Path(project_config.storage.external_path)
        
        for sm_config in project_config.submodules:
            sm_notes_path = external_path / sm_config.name
            notes_status = "✅ Exists" if sm_notes_path.exists() else "❌ Missing"
            sync_status = "✅ In sync"  # TODO: Implement actual sync check
            todo_count = "0 open"  # TODO: Count actual TODOs
            last_updated = "Unknown"  # TODO: Get actual timestamp
            
            table.add_row(sm_config.name, notes_status, sync_status, todo_count, last_updated)
        
        console.print(table)
        
        # Show summary
        console.print(f"\n[blue]📁 External notes:[/blue] {external_path}")
        console.print(f"[blue]⚙️  Config:[/blue] {config_manager.project_root / '.dev-notes' / 'config.yaml'}")
    
    # TODO: Implement status logic for other formats
    if format_type != "table":
        console.print("[yellow]⚠️  Other formats implementation pending[/yellow]")

@app.command()
def changelog(
    since: Optional[str] = typer.Option(
        None,
        "--since",
        help="Generate changelog since date/tag"
    ),
    format_type: str = typer.Option(
        "markdown",
        "--format",
        help="Output format: markdown, json"
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        help="Output file path"
    )
):
    """Generate CHANGELOG from TODOs and commits"""
    console.print("[green]📋 Generating CHANGELOG[/green]")
    
    if since:
        console.print(f"[blue]Since:[/blue] {since}")
    
    # TODO: Implement changelog generation
    console.print("[yellow]⚠️  Changelog generation implementation pending[/yellow]")

@app.command()
def doctor(
    fix: bool = typer.Option(
        False,
        "--fix",
        help="Attempt to fix issues automatically"
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose", 
        help="Show detailed diagnostic information"
    )
):
    """Diagnose and fix common issues"""
    console.print("[green]🔍 Running diagnostics...[/green]")
    
    # Load configurations
    config_manager = Config()
    project_config = config_manager.load_project_config()
    
    table = Table(title="Health Check")
    table.add_column("Check", style="cyan")
    table.add_column("Status", style="white")
    table.add_column("Details", style="yellow")
    
    # Check project config
    if project_config:
        table.add_row("Project config", "✅ OK", f"Found in {config_manager.project_root}")
        
        # Check external notes path
        external_path = Path(project_config.storage.external_path)
        if external_path.exists():
            table.add_row("External notes", "✅ OK", f"{external_path}")
        else:
            table.add_row("External notes", "❌ Missing", f"{external_path}")
            if fix:
                external_path.mkdir(parents=True, exist_ok=True)
                console.print(f"[green]🔧 Created external notes directory: {external_path}[/green]")
        
        # Check submodule directories
        missing_count = 0
        for sm_config in project_config.submodules:
            sm_path = Path(project_config.root) / sm_config.path
            if not sm_path.exists():
                missing_count += 1
        
        if missing_count == 0:
            table.add_row("Submodules", "✅ OK", f"{len(project_config.submodules)} submodules found")
        else:
            table.add_row("Submodules", "⚠️  Warning", f"{missing_count} submodules missing")
    
    else:
        table.add_row("Project config", "❌ Missing", "Run 'vdev init' to initialize")
    
    # Check templates directory (TODO: implement when we have templates)
    table.add_row("Templates", "⚠️  Pending", "Template system not implemented")
    
    # Check Git repository
    git_dir = config_manager.project_root / ".git"
    if git_dir.exists():
        table.add_row("Git repository", "✅ OK", "Git repository detected")
    else:
        table.add_row("Git repository", "⚠️  Warning", "No Git repository found")
    
    console.print(table)
    
    if fix:
        console.print("[yellow]🔧 Auto-fix mode completed[/yellow]")

@app.command("version")
def show_version():
    """Show version information"""
    from . import __version__
    console.print(f"[green]vdev version:[/green] {__version__}")

if __name__ == "__main__":
    app()
