# SAF.AI Dev-Tools

Development workflow management system for multi-submodule projects.

## Overview

`rdev` is a CLI tool that manages development notes, documentation, and workflows across complex projects with multiple submodules. It synchronizes notes with project files, tracks TODOs, and enforces consistent development practices.

## Features

- 📝 **Note Management**: Organize development notes across submodules
- 🔄 **Bi-directional Sync**: Keep notes and project docs in sync
- ✅ **TODO Tracking**: Aggregate and manage TODOs across all submodules
- 📋 **Templates**: Consistent note-taking with customizable templates
- 🔗 **Git Integration**: Link commits to TODOs, generate CHANGELOGs
- 🏗️ **Multi-Language**: Support Rust, TypeScript, Python, and more

## Quick Start

```bash
# Install dev-tools
pip install -e ~/projects/saf.ai/dev-tools

# Initialize in your project
cd ~/projects/your-project
rdev init

# Generate notes for all submodules  
rdev generate-notes --all

# Create a daily development note
rdev create-note daily --submodule your-submodule

# Sync notes to project documentation
rdev sync --dry-run
rdev sync
```

## Architecture

- **Hybrid Storage**: External notes (`~/dev-notes/`) + project config (`.dev-notes/`)
- **Template System**: Tech-stack specific templates for consistent documentation
- **Git Integration**: Hooks, commit linking, and CHANGELOG generation
- **Cross-Platform**: Works on Linux and macOS

## Project Structure

```
dev-tools/
├── src/rdev/          # CLI package
├── templates/         # Note templates
├── docs/             # Documentation
└── examples/         # Example configurations
```

## License

MIT License - See [LICENSE](LICENSE) for details.
