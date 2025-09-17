#!/bin/bash

# Script to set up GitHub remote and push branches
# Run this after creating the GitHub repository manually

echo "🚀 Setting up GitHub remote for vibe-dev..."

# Check if user provided GitHub username as argument
if [ $# -eq 0 ]; then
    echo "Usage: ./setup-github-remote.sh <github-username>"
    echo "Example: ./setup-github-remote.sh yourusername"
    exit 1
fi

GITHUB_USER=$1
REPO_NAME="vibe-dev"

echo "📡 Adding remote origin..."
git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git

echo "🌿 Pushing main branch..."
git push -u origin main

echo "🌿 Pushing develop branch..."
git push -u origin develop

echo "✅ Repository setup complete!"
echo "🔗 Repository URL: https://github.com/$GITHUB_USER/$REPO_NAME"
echo ""
echo "Git Flow branches configured:"
echo "  - main (production releases)"
echo "  - develop (active development)"
echo "  - feature/* (new features)"
echo "  - release/* (release preparation)"  
echo "  - hotfix/* (urgent fixes)"
echo ""
echo "🎉 Ready to start development with git flow!"
echo ""
echo "Example git flow commands:"
echo "  git flow feature start new-feature"
echo "  git flow feature finish new-feature"
echo "  git flow release start 0.2.0"
echo "  git flow release finish 0.2.0"

