# Git Flow Workflow for Vibe-Dev

This project uses **Git Flow** for branch management and release workflow.

## Branch Structure

- **`main`** - Production-ready releases only
- **`develop`** - Active development, integration branch
- **`feature/*`** - New features (branched from develop)
- **`release/*`** - Release preparation (branched from develop)  
- **`hotfix/*`** - Urgent production fixes (branched from main)

## Development Workflow

### Starting a New Feature

```bash
# Create and switch to a new feature branch
git flow feature start feature-name

# Work on your feature...
git add .
git commit -m "Implement feature functionality"

# Finish the feature (merges into develop)
git flow feature finish feature-name
```

### Preparing a Release

```bash
# Create a release branch
git flow release start 0.2.0

# Finalize release (version bumps, changelog, etc.)
git add .
git commit -m "Prepare release 0.2.0"

# Finish release (merges into main and develop, creates tag)
git flow release finish 0.2.0
```

### Emergency Hotfix

```bash
# Create hotfix branch from main
git flow hotfix start hotfix-name

# Fix the critical issue...
git add .
git commit -m "Fix critical bug"

# Finish hotfix (merges into main and develop)
git flow hotfix finish hotfix-name
```

## Release Process

1. **Feature Development** → `feature/*` branches
2. **Integration Testing** → `develop` branch  
3. **Release Preparation** → `release/*` branch
4. **Production Deploy** → `main` branch
5. **Emergency Fixes** → `hotfix/*` branches

## Commit Message Convention

Use conventional commit format:

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding/updating tests
- `chore:` - Maintenance tasks

Examples:
```
feat: add project auto-discovery for Rust projects
fix: resolve sync issue with TODO frontmatter parsing
docs: update CLI command examples in README
```

## Current Status

- ✅ Git Flow initialized
- ✅ Main and develop branches ready
- ⏳ GitHub repository setup (manual step required)
- ⏳ Branch protection rules (after GitHub setup)

## Next Steps

1. Create GitHub repository manually
2. Run `./setup-github-remote.sh <username>` 
3. Set up branch protection rules on GitHub
4. Start first feature development

