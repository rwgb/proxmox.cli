"""Shared fixtures. No test ever talks to a real Proxmox server."""

import pytest
from click.testing import CliRunner

from proxmox_cli import client
from proxmox_cli.cli import main
from proxmox_cli.config import Config


class FakeProxmox:
    """Stands in for proxmoxer.ProxmoxAPI: records calls and returns canned replies.

    ``replies`` maps ("GET", "/nodes") to the data to return, or to an exception to raise.
    Anything else returns None, as Proxmox does for most writes.
    """

    def __init__(self):
        self.connections = []
        self.calls = []
        self.replies = {}

    def connect(self, host, **kwargs):
        self.connections.append({"host": host, **kwargs})
        return _Resource(self, "")

    def request(self, method, path, params):
        self.calls.append((method, path, params))
        reply = self.replies.get((method, path))
        if isinstance(reply, Exception):
            raise reply
        return reply


class _Resource:
    """Builds a path the way proxmoxer does: api.nodes("pve1").qemu(100).status.start.post()."""

    def __init__(self, fake, path):
        self._fake = fake
        self._path = path

    def __getattr__(self, name):
        if name in ("get", "post", "put", "delete"):
            return lambda **params: self._fake.request(name.upper(), self._path, params)
        return _Resource(self._fake, f"{self._path}/{name}")

    def __call__(self, resource_id):
        return _Resource(self._fake, f"{self._path}/{resource_id}")


@pytest.fixture(autouse=True)
def isolated_config(tmp_path, monkeypatch):
    """Never read the developer's own config file, which may hold real credentials."""
    path = tmp_path / "config.yaml"
    monkeypatch.setattr(Config, "DEFAULT_CONFIG_PATH", path)
    return path


@pytest.fixture(autouse=True)
def fake(monkeypatch):
    """Replace the Proxmox connection for every test."""
    fake = FakeProxmox()
    monkeypatch.setattr(client, "ProxmoxAPI", fake.connect)
    return fake


@pytest.fixture
def run():
    """Run the CLI with a dummy host and password."""

    def _run(*args):
        return CliRunner().invoke(main, ["--host", "pve.test", "--password", "dummy", *args])

    return _run
