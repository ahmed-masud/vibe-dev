# Enhanced create_note implementation using Jinja2 templates

import datetime
import os
from pathlib import Path
from jinja2 import Template, FileSystemLoader, Environment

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
