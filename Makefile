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

### Start the web interface backend server
web-start:
	cd web/backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
HELP_G2 += web-start

### Install web interface dependencies
web-install:
	cd web/backend && pip install -r requirements.txt
HELP_G2 += web-install

### Test web interface backend
web-test:
	cd web/backend && python -m pytest tests/ -v
HELP_G2 += web-test

### Show web interface info
web-info:
	@echo "🌐 VibeDev Web Interface"
	@echo "========================"
	@echo ""
	@echo "Backend: FastAPI + SQLAlchemy"
	@echo "Frontend: React (planned)"
	@echo "Database: SQLite (dev) / PostgreSQL (prod)"
	@echo ""
	@echo "Development URLs:"
	@echo "  • API Server: http://localhost:8000"
	@echo "  • API Docs: http://localhost:8000/api/docs"
	@echo "  • ReDoc: http://localhost:8000/api/redoc"
	@echo ""
	@echo "Default Credentials:"
	@echo "  • Username: admin"
	@echo "  • Password: changeme123"
	@echo "  • ⚠️  Change in production!"
	@echo ""
	@echo "Commands:"
	@echo "  make web-install  # Install dependencies"
	@echo "  make web-start    # Start development server"
	@echo "  make web-test     # Run tests"
HELP_G2 += web-info
