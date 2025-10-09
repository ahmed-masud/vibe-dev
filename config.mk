# Configuration file for vibe-dev project
# This file contains project-specific variables and settings

# Project information
PROJECT_NAME := vibe-dev
PROJECT_DESCRIPTION := Development workflow management system for multi-submodule projects
PROJECT_VERSION := 0.1.0

# Python configuration
PYTHON := python3
PIP := pip3
VENV_DIR := .venv

# Branch Solver configuration - using makefile directory variables
BRANCH_SOLVER_DIR := $(mkutils.makefiledir)/tools
BRANCH_CLI := $(BRANCH_SOLVER_DIR)/branch_cli.py
BRANCH_SOLVER := $(BRANCH_SOLVER_DIR)/branch_solver.py
EXAMPLE_SCRIPT := $(BRANCH_SOLVER_DIR)/example_dependency_troubleshooting.py

# Default problem name for demos
DEFAULT_PROBLEM := demo_problem

# Session file patterns (relative to project root)
SESSION_PATTERN := .branch_session_*.json

# Development tools
DEV_REQUIREMENTS := pytest pytest-cov black isort mypy pre-commit
PROD_REQUIREMENTS := typer[all] rich ruamel.yaml jinja2 gitpython pathspec click pydantic

# Build configuration - using makefile directory variables
BUILD_DIR := $(mkutils.makefiledir)/build
DIST_DIR := $(mkutils.makefiledir)/dist
DOCS_DIR := $(mkutils.makefiledir)/docs
SRC_DIR := $(mkutils.makefiledir)/src
TESTS_DIR := $(mkutils.makefiledir)/tests

# Clean up patterns
CLEAN_FILES := *.pyc __pycache__ .pytest_cache .coverage .mypy_cache
CLEAN_DIRS := $(BUILD_DIR) $(DIST_DIR) *.egg-info

# Help groups
HELP_G1 := branch-create branch-execute branch-execute-all branch-list branch-compare branch-rollback
HELP_G2 := branch-demo branch-example branch-clean install-dev test lint format clean branch-sessions branch-usage-examples
