# SAF.AI Dev-Tools

Development workflow management system for multi-submodule projects.

## Overview

`vdev` is a CLI tool that manages development notes, documentation, and workflows across complex projects with multiple submodules. It synchronizes notes with project files, tracks TODOs, and enforces consistent development practices.

## Features

- 📝 **Note Management**: Organize development notes across submodules
- 🔄 **Bi-directional Sync**: Keep notes and project docs in sync
- ✅ **TODO Tracking**: Aggregate and manage TODOs across all submodules
- 📋 **Templates**: Consistent note-taking with customizable templates
- 🔗 **Git Integration**: Link commits to TODOs, generate CHANGELOGs
- 🏗️ **Multi-Language**: Support Rust, TypeScript, Python, and more

## Quick Start

```bash
# Install vibe-dev
pip install -e ~/projects/saf.ai/vibe-dev

# Initialize in your project
cd ~/projects/your-project
vdev init

# Generate notes for all submodules  
vdev generate-notes --all

# Create a daily development note
vdev create-note daily --submodule your-submodule

# Sync notes to project documentation
vdev sync --dry-run
vdev sync
```

## Architecture

- **Hybrid Storage**: External notes (`~/dev-notes/`) + project config (`.dev-notes/`)
- **Template System**: Tech-stack specific templates for consistent documentation
- **Git Integration**: Hooks, commit linking, and CHANGELOG generation
- **Cross-Platform**: Works on Linux and macOS

## Project Structure

```
vibe-dev/
├── src/vdev/          # CLI package
├── templates/         # Note templates
├── docs/             # Documentation
└── examples/         # Example configurations
```

## License

MIT License - See [LICENSE](LICENSE) for details.
