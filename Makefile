# Main Makefile for vibe-dev project
# Branch Solver - Multi-Path Problem Resolution Framework

### Create a new solution branch for a problem
branch-create:
	@if [ -z "$(PROBLEM)" ] || [ -z "$(BRANCH)" ] || [ -z "$(DESC)" ]; then \
		echo "Usage: make branch-create PROBLEM=<name> BRANCH=<name> DESC='<description>'"; \
		echo "       Optional: COMMANDS='cmd1;cmd2' ROLLBACK='undo1;undo2'"; \
		exit 1; \
	fi
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) create "$(PROBLEM)" "$(BRANCH)" "$(DESC)" \
		$(if $(COMMANDS),--commands "$(COMMANDS)") \
		$(if $(ROLLBACK),--rollback-commands "$(ROLLBACK)")
HELP_G1 += branch-create

### Execute a specific branch solution
branch-execute:
	@if [ -z "$(PROBLEM)" ] || [ -z "$(BRANCH)" ]; then \
		echo "Usage: make branch-execute PROBLEM=<name> BRANCH=<name> [DRY=1]"; \
		exit 1; \
	fi
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) execute "$(PROBLEM)" "$(BRANCH)" $(if $(DRY),--dry-run)
HELP_G1 += branch-execute

### Execute all branches for a problem
branch-execute-all:
	@if [ -z "$(PROBLEM)" ]; then \
		echo "Usage: make branch-execute-all PROBLEM=<name> [DRY=1]"; \
		exit 1; \
	fi
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) execute-all "$(PROBLEM)" $(if $(DRY),--dry-run)
HELP_G1 += branch-execute-all

### List all branches for a problem
branch-list:
	@if [ -z "$(PROBLEM)" ]; then \
		echo "Usage: make branch-list PROBLEM=<name>"; \
		exit 1; \
	fi
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) list "$(PROBLEM)"
HELP_G1 += branch-list

### Compare results across all branches
branch-compare:
	@if [ -z "$(PROBLEM)" ]; then \
		echo "Usage: make branch-compare PROBLEM=<name> [FORMAT=json]"; \
		exit 1; \
	fi
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) compare "$(PROBLEM)" $(if $(FORMAT),--format "$(FORMAT)")
HELP_G1 += branch-compare

### Rollback changes made by a specific branch
branch-rollback:
	@if [ -z "$(PROBLEM)" ] || [ -z "$(BRANCH)" ]; then \
		echo "Usage: make branch-rollback PROBLEM=<name> BRANCH=<name>"; \
		exit 1; \
	fi
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) rollback "$(PROBLEM)" "$(BRANCH)"
HELP_G1 += branch-rollback

### Run interactive branch solver demo
branch-demo:
	@echo "🎯 Running Branch Solver Demo"
	@echo "============================="
	@echo ""
	@echo "Creating demo branches for dependency issues..."
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) create $(DEFAULT_PROBLEM) conservative_approach "Downgrade to stable versions" \
		--commands "echo 'Would downgrade dependencies'" \
		--rollback-commands "echo 'Would restore original versions'"
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) create $(DEFAULT_PROBLEM) progressive_approach "Upgrade to latest versions" \
		--commands "echo 'Would upgrade dependencies'" \
		--rollback-commands "echo 'Would restore original versions'"
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) create $(DEFAULT_PROBLEM) alternative_approach "Switch to different library" \
		--commands "echo 'Would install alternative library'" \
		--rollback-commands "echo 'Would uninstall alternative'"
	@echo ""
	@echo "Listing all branches:"
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) list $(DEFAULT_PROBLEM)
	@echo ""
	@echo "Dry-run execution:"
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) execute-all $(DEFAULT_PROBLEM) --dry-run
	@echo ""
	@echo "Comparison:"
	cd $(mkutils.makefiledir) && $(PYTHON) $(BRANCH_CLI) compare $(DEFAULT_PROBLEM)
HELP_G2 += branch-demo

### Run comprehensive dependency troubleshooting example
branch-example:
	@echo "🔧 Running Dependency Troubleshooting Example"
	cd $(mkutils.makefiledir) && $(PYTHON) $(EXAMPLE_SCRIPT)
HELP_G2 += branch-example

### Clean up all branch session files
branch-clean:
	@echo "🧹 Cleaning up branch session files..."
	cd $(mkutils.makefiledir) && find . -name "$(SESSION_PATTERN)" -delete -print | sed 's/^/  Removed: /'
	@echo "✅ Branch session files cleaned"
HELP_G2 += branch-clean

### Install development dependencies
install-dev:
	$(PIP) install --upgrade pip
	$(PIP) install $(DEV_REQUIREMENTS)
	cd $(mkutils.makefiledir) && $(PIP) install -e .
HELP_G2 += install-dev

### Run tests with pytest
test:
	cd $(mkutils.makefiledir) && $(PYTHON) -m pytest $(TESTS_DIR) -v
HELP_G2 += test

### Lint code with black, isort and mypy
lint:
	cd $(mkutils.makefiledir) && $(PYTHON) -m black --check $(SRC_DIR) $(TESTS_DIR) tools/
	cd $(mkutils.makefiledir) && $(PYTHON) -m isort --check-only $(SRC_DIR) $(TESTS_DIR) tools/
	cd $(mkutils.makefiledir) && $(PYTHON) -m mypy $(SRC_DIR)
HELP_G2 += lint

### Format code with black and isort
format:
	cd $(mkutils.makefiledir) && $(PYTHON) -m black $(SRC_DIR) $(TESTS_DIR) tools/
	cd $(mkutils.makefiledir) && $(PYTHON) -m isort $(SRC_DIR) $(TESTS_DIR) tools/
HELP_G2 += format

### Show active branch sessions
branch-sessions:
	@echo "📋 Active Branch Sessions:"
	@echo "=========================="
	@cd $(mkutils.makefiledir) && find . -name "$(SESSION_PATTERN)" -exec basename {} .json \; | sed 's/\.branch_session_/  • /' | sort || echo "  No active sessions found"
HELP_G2 += branch-sessions

### Show branch solver usage examples
branch-usage-examples:
	@echo "🚀 Branch Solver Usage Examples"
	@echo "================================"
	@echo ""
	@echo "1. Create branches for dependency conflicts:"
	@echo "   make branch-create PROBLEM=click_typer_issue BRANCH=downgrade_click \\"
	@echo "     DESC='Downgrade click version' COMMANDS='pip install click==8.1.8'"
	@echo ""
	@echo "2. Execute with dry-run first:"
	@echo "   make branch-execute-all PROBLEM=click_typer_issue DRY=1"
	@echo ""
	@echo "3. Execute specific branch:"
	@echo "   make branch-execute PROBLEM=click_typer_issue BRANCH=downgrade_click"
	@echo ""
	@echo "4. Compare all branches:"
	@echo "   make branch-compare PROBLEM=click_typer_issue"
	@echo ""
	@echo "5. Get JSON comparison:"
	@echo "   make branch-compare PROBLEM=click_typer_issue FORMAT=json"
	@echo ""
	@echo "6. Rollback if needed:"
	@echo "   make branch-rollback PROBLEM=click_typer_issue BRANCH=downgrade_click"
	@echo ""
	@echo "7. Clean up sessions:"
	@echo "   make branch-clean"
HELP_G2 += branch-usage-examples

# Standard clean targets
CLEAN_TARGETS := branch-clean
CLEAN_FILES += $(SESSION_PATTERN)

.PHONY: branch-create branch-execute branch-execute-all branch-list branch-compare branch-rollback
.PHONY: branch-demo branch-example branch-clean branch-usage-examples branch-sessions  
.PHONY: install-dev test lint format


# Web Interface Configuration Variables
WEB_HOST ?= 127.0.0.1
WEB_PORT ?= 8000
WEB_RELOAD ?= true

### Start the web interface backend server with custom host/port
web-start:
	@echo "🌐 Starting VibeDev Web Interface..."
	@echo "   Host: $(WEB_HOST)"
	@echo "   Port: $(WEB_PORT)"
	@echo "   URL:  http://$(WEB_HOST):$(WEB_PORT)"
	@echo "   Docs: http://$(WEB_HOST):$(WEB_PORT)/api/docs"
	cd web/backend && WEB_HOST=$(WEB_HOST) WEB_PORT=$(WEB_PORT) python -m uvicorn app.main:app --reload --host $(WEB_HOST) --port $(WEB_PORT)
HELP_G2 += web-start

### Start web interface on localhost (127.0.0.1:8000)
web-start-local:
	$(MAKE) web-start WEB_HOST=127.0.0.1 WEB_PORT=9010
HELP_G2 += web-start-local

### Start web interface for remote access (0.0.0.0:8000)
web-start-remote:
	$(MAKE) web-start WEB_HOST=0.0.0.0 WEB_PORT=9010
HELP_G2 += web-start-remote

### Start web interface for development (0.0.0.0:3001)
web-start-dev:
	$(MAKE) web-start WEB_HOST=0.0.0.0 WEB_PORT=3001
HELP_G2 += web-start-dev

### Start web interface for testing (127.0.0.1:9000)
web-start-test:
	$(MAKE) web-start WEB_HOST=127.0.0.1 WEB_PORT=9000
HELP_G2 += web-start-test

### Install web interface dependencies
web-install:
	cd web/backend && pip install -r requirements.txt
HELP_G2 += web-install

### Test web interface backend
web-test:
	cd web/backend && python -m pytest tests/ -v
HELP_G2 += web-test

### Show web interface configuration and options
web-info:
	@echo "🌐 VibeDev Web Interface"
	@echo "========================"
	@echo ""
	@echo "Backend: FastAPI + SQLAlchemy"
	@echo "Frontend: React (planned)"
	@echo "Database: SQLite (dev) / PostgreSQL (prod)"
	@echo ""
	@echo "Current Configuration:"
	@echo "  • Host: $(WEB_HOST)"
	@echo "  • Port: $(WEB_PORT)"
	@echo "  • URL:  http://$(WEB_HOST):$(WEB_PORT)"
	@echo ""
	@echo "Quick Start Options:"
	@echo "  make web-start-local    # 127.0.0.1:9010 (localhost only)"
	@echo "  make web-start-remote   # 0.0.0.0:9010 (allow remote access)"
	@echo "  make web-start-dev      # 0.0.0.0:9008 (development port)"
	@echo "  make web-start-test     # 127.0.0.1:9009 (testing port)"
	@echo ""
	@echo "Custom Configuration:"
	@echo "  make web-start WEB_HOST=192.168.1.100 WEB_PORT=8080"
	@echo "  WEB_HOST=0.0.0.0 WEB_PORT=5000 make web-start"
	@echo ""
	@echo "Environment Variables:"
	@echo "  WEB_HOST    - Server host (default: 127.0.0.1)"
	@echo "  WEB_PORT    - Server port (default: 9010)"
	@echo "  ENVIRONMENT - development/production"
	@echo ""
	@echo "Default Credentials:"
	@echo "  • Username: admin"
	@echo "  • Password: changeme123"
	@echo "  • ⚠️  Change in production!"
HELP_G2 += web-info

### Show current web interface configuration
web-config:
	@echo "📋 Current Web Interface Configuration"
	@echo "======================================"
	@echo "Host: $(WEB_HOST)"
	@echo "Port: $(WEB_PORT)"
	@echo "URL:  http://$(WEB_HOST):$(WEB_PORT)"
	@echo "Docs: http://$(WEB_HOST):$(WEB_PORT)/api/docs"
	@echo ""
	@echo "Environment Variables:"
	@echo "WEB_HOST=${WEB_HOST}"
	@echo "WEB_PORT=${WEB_PORT}"
	@echo "ENVIRONMENT=$${ENVIRONMENT:-development}"
HELP_G2 += web-config

### Stop web interface (if running in background)
web-stop:
	@echo "🛑 Stopping web interface processes on port $(WEB_PORT)..."
	@pkill -f "uvicorn.*$(WEB_PORT)" || echo "No processes found on port $(WEB_PORT)"
HELP_G2 += web-stop

### Show Git branch status and upstream tracking
git-branch-status:
	@echo "📋 Git Branch Status"
	@echo "==================="
	@echo ""
	@echo "Local branches:"
	@git branch -v
	@echo ""
	@echo "Remote branches:"
	@git branch -r
	@echo ""
	@echo "Current branch:"
	@git branch --show-current
	@echo ""
	@echo "Upstream tracking:"
	@git branch -vv | grep -E "\[(origin/|no upstream)\]" || echo "  All branches have upstream tracking"
	@echo ""
	@echo "✅ Feature branches should NOT have upstream tracking during development"
	@echo "✅ Only develop and main should be tracked upstream"
HELP_G2 += git-branch-status

### Verify feature branch is local only  
git-verify-local:
	@branch=$$(git branch --show-current); \
	if echo "$$branch" | grep -q "^feature/"; then \
		if git branch -r | grep -q "origin/$$branch"; then \
			echo "⚠️  WARNING: Feature branch $$branch is tracked upstream!"; \
			echo "   Consider keeping feature branches local during development."; \
		else \
			echo "✅ Feature branch $$branch is local only - good practice!"; \
		fi; \
	else \
		echo "ℹ️  Not on a feature branch (current: $$branch)"; \
	fi
HELP_G2 += git-verify-local

# Frontend Development Commands
# ============================

.PHONY: frontend-info frontend-install frontend-start frontend-build frontend-clean frontend-dev
frontend-info: ## Show frontend information and available commands
	@echo "🎨 VibeDev React Frontend"
	@echo "========================"
	@echo ""
	@echo "Technology Stack:"
	@echo "  • React 18 + TypeScript"
	@echo "  • Vite (build tool)"
	@echo "  • Tailwind CSS (styling)"
	@echo "  • React Router (routing)"
	@echo "  • TanStack Query (data fetching)"
	@echo "  • Axios (API client)"
	@echo ""
	@echo "Frontend Commands:"
	@echo ""
	@echo "Network Access:"
	@echo "  • Frontend: http://192.168.1.161:9000-9002"
	@echo "  • Backend:  http://192.168.1.161:9010"
	@echo "  • API Docs: http://192.168.1.161:9010/api/docs"
	@echo "  make frontend-install    # Install frontend dependencies"
	@echo "  make frontend-dev        # Start development server (network: 9000-9002)"
	@echo "  make frontend-build      # Build for production"
	@echo "  make frontend-preview    # Preview production build"
	@echo "  make frontend-clean      # Clean build artifacts"
	@echo ""
	@echo "Full Stack Commands:"
	@echo "  make fullstack-dev       # Start both backend and frontend"
	@echo "  make fullstack-build     # Build both backend and frontend"

frontend-install: ## Install frontend dependencies
	@echo "📦 Installing frontend dependencies..."
	cd web/frontend && npm install

frontend-dev: ## Start frontend development server
	@echo "🎨 Starting frontend development server..."
	@echo "Frontend will be available at:"; @echo "  • Local: http://localhost:9000-9002"; @echo "  • Network: http://192.168.1.161:9000-9002"
	@echo "Backend API should be running at: $(WEB_HOST):$(WEB_PORT)"
	cd web/frontend && npm run dev

frontend-build: ## Build frontend for production
	@echo "🔨 Building frontend for production..."
	cd web/frontend && npm run build

frontend-preview: ## Preview production build
	@echo "👁️  Previewing production build..."
	cd web/frontend && npm run preview

frontend-clean: ## Clean frontend build artifacts
	@echo "🧹 Cleaning frontend build artifacts..."
	cd web/frontend && rm -rf dist node_modules/.vite

# Full Stack Development Commands
# ===============================

.PHONY: fullstack-dev fullstack-build fullstack-install
fullstack-install: web-install frontend-install ## Install all dependencies (backend + frontend)

fullstack-build: web-build frontend-build ## Build both backend and frontend

fullstack-dev: ## Start both backend and frontend in development mode
	@echo "🚀 Starting full stack development environment..."
	@echo ""
	@echo "This will start:"
	@echo "  • Backend API at $(WEB_HOST):$(WEB_PORT)"
	@echo "  • Frontend Dev Server at localhost:5173"
	@echo ""
	@echo "Press Ctrl+C to stop both servers"
	@echo ""
	$(MAKE) web-start & $(MAKE) frontend-dev

# Update help to include new commands
help: ## Show this help message
	@echo "🛠️  VibeDev Development Environment"
	@echo "=================================="
	@echo ""
	@echo "Core Development:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | head -20 | sed 's/.*\/[^:]*://' | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Web Interface:"
	@grep -E '^web-.*:.*?## .*$$' $(MAKEFILE_LIST) | head -10 | sed 's/.*\/[^:]*://' | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Frontend:"
	@grep -E '^frontend-.*:.*?## .*$$' $(MAKEFILE_LIST) | head -10 | sed 's/.*\/[^:]*://' | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Full Stack:"
	@grep -E '^fullstack-.*:.*?## .*$$' $(MAKEFILE_LIST) | head -10 | sed 's/.*\/[^:]*://' | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "For detailed help on specific components:"
	@echo "  make web-info        # Web interface details"
	@echo "  make frontend-info   # Frontend details"
	@echo "  make git-info        # Git workflow details"
