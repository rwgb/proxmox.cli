# Releasing

Publishing a GitHub release runs the tests, builds the package and uploads it to PyPI. A version
uploaded to PyPI can never be replaced, only followed by a newer one.

## Every release

1. Open a pull request that changes two files:
   - `src/proxmox_cli/__init__.py`: the new `__version__`. This is the only place the version lives.
   - `CHANGELOG.md`: rename **Unreleased** to the version and date, add an empty **Unreleased**, and update the links at the bottom.
2. Merge it once the checks are green.
3. On GitHub, draft a new release from `main` with the tag `vX.Y.Z`, paste the changelog section, and publish it.
4. Approve the `pypi` step if the environment asks for it, then check the new version with `pip install --upgrade proxmox-cli`.

The upload stops if the tag doesn't match the package version.

The project follows [Semantic Versioning](https://semver.org). While it is below 1.0, a breaking
change raises the middle number and a fix raises the last one.

## One-time setup, before the first release from this process

The upload uses [trusted publishing](https://docs.pypi.org/trusted-publishers/), so GitHub stores no PyPI token.

1. On PyPI, open the `proxmox-cli` project, then **Publishing**, and add a GitHub publisher: owner `rwgb`, repository `proxmox.cli`, workflow `publish.yml`, environment `pypi`.
2. On GitHub, under **Settings > Environments**, create `pypi`, add yourself as a required reviewer, turn off administrator bypass and allow only tags matching `v*`. Without this, GitHub creates the environment unprotected.
3. Delete the `PYPI_API_TOKEN` secret on GitHub and revoke the token on PyPI, along with any copy in `~/.pypirc`. Older branches still hold a workflow that would use it.
4. Add a tag ruleset for `v*` that limits who can create, move or delete release tags.
