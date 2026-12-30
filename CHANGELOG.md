# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- Python 3.11 or later is required; 3.8, 3.9 and 3.10 no longer get security fixes
- Releases upload to PyPI through trusted publishing, after the tests pass

## [0.4.2] - 2025-11-13

### Added
- `storage create`, with content types, sharing, node limits and backup retention

## [0.4.1] - 2025-11-11

### Added
- Container templates: `container templates`, `available-templates` and `download-template`
- `container create`

## [0.4.0] - 2025-11-09

### Added
- Resource pools: `pool list`, `create`, `delete`, `update`, `show`, `add-member` and `remove-member`

## [0.3.0] - 2025-11-01

Tagged `0.2.0` on GitHub but published to PyPI as 0.3.0. There is no 0.2.0 on PyPI.

### Added
- `vm create`, `vm clone` and `vm templates`
- `image list` and `image info`

## [0.1.0] - 2025-10-30

### Added
- Initial release of Proxmox CLI
- Virtual machine management commands (list, start, stop, status)
- LXC container management commands (list, start, stop)
- Node management commands (list, status)
- Storage management commands (list)
- User management commands (create, delete, update, list, show, set-password)
- Group management commands (create, delete, update, list, show)
- Role management commands (create, delete, update, list, show)
- ACL/permissions management commands (list, add, remove)
- API token management commands (create, delete, update, list, show)
- JSON output format (default)
- Table output format support
- YAML output format support
- Plain text output format support
- Configuration file support (~/.config/proxmox-cli/config.yaml)
- SSL verification control
- API token authentication
- Password authentication
- Comprehensive documentation
- IAM documentation with examples
- API documentation
- Contributing guidelines

### Features
- Multi-format output (JSON, Table, YAML, Plain)
- Flexible authentication (password or API token)
- Path-based permissions (ACLs)
- Privilege separation for API tokens
- Offline node handling
- Error handling with JSON error responses
- Filtered output for cleaner tables
- User-friendly help messages

### Documentation
- README.md with installation and usage
- API.md with programmatic usage examples
- CONTRIBUTING.md with development guidelines
- IAM.md with identity and access management guide
- RELEASE.md with publishing instructions

[Unreleased]: https://github.com/rwgb/proxmox.cli/compare/v0.4.2...HEAD
[0.4.2]: https://github.com/rwgb/proxmox.cli/compare/v0.4.1...v0.4.2
[0.4.1]: https://github.com/rwgb/proxmox.cli/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/rwgb/proxmox.cli/compare/0.2.0...v0.4.0
[0.3.0]: https://github.com/rwgb/proxmox.cli/compare/0.1.0...0.2.0
[0.1.0]: https://github.com/rwgb/proxmox.cli/releases/tag/0.1.0
