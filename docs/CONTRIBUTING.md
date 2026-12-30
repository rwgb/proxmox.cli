# Contributing to Proxmox CLI

Thank you for your interest in contributing to Proxmox CLI!

## Development Setup

1. Clone the repository:
```bash
git clone https://github.com/rwgb/proxmox.cli.git
cd proxmox.cli
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
make install-dev
```

## Before You Start

[BACKLOG.md](../BACKLOG.md) is the ranked list of what comes next. For anything that isn't on it,
open an issue first so it can be ranked.

## Checks

```bash
make format   # black and isort
make lint     # black, isort, flake8 and mypy, as CI runs them
make test     # pytest with coverage
```

CI runs the same checks on Python 3.11 to 3.15, and also builds and installs the package.

Tests never contact a Proxmox server. Use the `run` and `fake` fixtures in `tests/conftest.py` to
check what a command sends and prints. A test marked `xfail` is a known bug from the backlog, so
remove the marker when you fix it.

## Pull Request Process

1. Fork the repository, or create a branch if you have access. `main` accepts changes only through pull requests.
2. Keep to one backlog item per pull request, and take it off the list in the same change.
3. Add tests, and a line under **Unreleased** in `CHANGELOG.md`.
4. Open the pull request. It can be merged once the `ci-ok` check is green.

## Commit Messages

Follow conventional commits format:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes
- `refactor:` - Code refactoring
- `test:` - Test changes
- `chore:` - Build/tooling changes

## Questions?

Feel free to open an issue for any questions or concerns.
