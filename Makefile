.PHONY: help install install-dev test lint format clean build act-test act-publish act-list

help:
	@echo "Available targets:"
	@echo "  install       - Install package"
	@echo "  install-dev   - Install package with development dependencies"
	@echo "  test          - Run tests"
	@echo "  lint          - Run linting"
	@echo "  format        - Format code"
	@echo "  clean         - Clean build artifacts"
	@echo "  build         - Build distribution packages"
	@echo "  act-test      - Run tests workflow locally with act (Python 3.11/Ubuntu)"
	@echo "  act-publish   - Run publish workflow locally with act"
	@echo "  act-list      - List all available workflows and jobs"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"

test:
	pytest

lint:
	black --check src/proxmox_cli tests
	isort --check-only src/proxmox_cli tests
	flake8 src/proxmox_cli tests
	mypy src/proxmox_cli

format:
	black src/proxmox_cli tests/
	isort src/proxmox_cli tests/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov/

build: clean
	pip install --upgrade build twine
	python -m build
	twine check --strict dist/*

# Act (local GitHub Actions) targets
act-test:
	./scripts/run-actions.sh tests --platform ubuntu-latest --python 3.11

act-publish:
	./scripts/run-actions.sh publish --event release --dry-run

act-list:
	./scripts/run-actions.sh all
