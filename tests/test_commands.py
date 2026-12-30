"""What each command sends to Proxmox and what it prints.

Tests marked xfail are known bugs from BACKLOG.md. They are strict: fixing the bug makes the
test pass, which fails the run until the marker is removed.
"""

import json

import pytest
import yaml
from click.testing import CliRunner

from proxmox_cli.cli import main
from proxmox_cli.utils import output


def known_bug(backlog_item):
    return pytest.mark.xfail(reason=f"Backlog: {backlog_item}", raises=AssertionError)


NODES = [{"node": "pve1", "status": "online"}, {"node": "pve2", "status": "offline"}]


def test_vm_list_merges_nodes_and_skips_one_that_fails(run, fake):
    fake.replies = {
        ("GET", "/nodes"): NODES,
        ("GET", "/nodes/pve1/qemu"): [{"vmid": 100, "name": "web", "status": "running"}],
        ("GET", "/nodes/pve2/qemu"): Exception("595 No route to host"),
    }
    result = run("vm", "list")
    assert [vm["name"] for vm in json.loads(result.output)] == ["web"]


@pytest.mark.parametrize(
    ("args", "path"),
    [
        (["vm", "start", "100", "-n", "pve1"], "/nodes/pve1/qemu/100/status/start"),
        (["vm", "stop", "100", "-n", "pve1"], "/nodes/pve1/qemu/100/status/stop"),
        (["container", "start", "200", "-n", "pve1"], "/nodes/pve1/lxc/200/status/start"),
        (["container", "stop", "200", "-n", "pve1"], "/nodes/pve1/lxc/200/status/stop"),
    ],
)
def test_power_commands(run, fake, args, path):
    assert run(*args).exit_code == 0
    assert fake.calls == [("POST", path, {})]


def test_vm_clone(run, fake):
    run("vm", "clone", "-n", "pve1", "--source-vmid", "9000", "--new-vmid", "101", "--name", "web")
    assert fake.calls == [
        ("POST", "/nodes/pve1/qemu/9000/clone", {"newid": 101, "name": "web"}),
    ]


def test_container_create(run, fake):
    template = "local:vztmpl/debian.tar.zst"
    run("container", "create", "200", template, "-n", "pve1", "--rootfs-size", "10")
    method, path, params = fake.calls[0]
    assert (method, path) == ("POST", "/nodes/pve1/lxc")
    assert params["ostemplate"] == template
    assert params["rootfs"] == "local-lvm:10"


def test_acl_remove_sends_delete(run, fake):
    run("acl", "remove", "-p", "/vms/100", "-r", "PVEAdmin", "-u", "dev@pve")
    assert fake.calls == [
        (
            "PUT",
            "/access/acl",
            {"path": "/vms/100", "roles": "PVEAdmin", "delete": 1, "users": "dev@pve"},
        ),
    ]


def test_token_create_returns_the_secret_once(run, fake):
    fake.replies = {
        ("POST", "/access/users/dev@pve/token/ci"): {"value": "dummy", "full-tokenid": "x"},
    }
    result = run("token", "create", "dev@pve", "ci")
    assert json.loads(result.output)["value"] == "dummy"
    assert fake.calls[0][2]["privsep"] == 1


def test_config_file_token_is_used(isolated_config, fake):
    isolated_config.write_text(
        "proxmox: {host: pve.test, user: ci@pve, token_name: ci, token_value: dummy}"
    )
    CliRunner().invoke(main, ["node", "list"])
    assert fake.connections[0]["user"] == "ci@pve"
    assert fake.connections[0]["token_name"] == "ci"


def test_missing_credentials_never_connect(fake):
    result = CliRunner().invoke(main, ["--host", "pve.test", "node", "list"])
    assert "Either password or token" in result.output
    assert fake.connections == []


@known_bug("make failures fail")
def test_failed_command_exits_nonzero(run, fake):
    fake.replies = {("GET", "/nodes"): Exception("401 Unauthorized")}
    assert run("node", "list").exit_code != 0


@known_bug("fix vm create")
def test_vm_create_disk_size(run, fake):
    run("vm", "create", "-n", "pve1", "--vmid", "101", "--name", "web")
    assert fake.calls[0][2]["scsi0"] == "local-lvm:32"


@known_bug("verify TLS by default")
def test_tls_is_verified_by_default(run, fake):
    run("node", "list")
    assert fake.connections[0]["verify_ssl"] is True


@known_bug("protect credentials")
def test_command_line_credentials_win(isolated_config, run, fake):
    isolated_config.write_text(
        "proxmox: {host: other.test, user: ci@pve, token_name: ci, token_value: dummy}"
    )
    run("--user", "root@pam", "node", "list")
    assert fake.connections[0]["user"] == "root@pam"
    assert fake.connections[0].get("password") == "dummy"


@known_bug("fix the output formats")
def test_yaml_output_is_yaml(run, fake):
    fake.replies = {("GET", "/nodes"): NODES}
    assert yaml.safe_load(run("--output", "yaml", "node", "list").output) == NODES


@known_bug("fix the output formats")
def test_table_keeps_values_under_their_headers(monkeypatch):
    tables = []
    monkeypatch.setattr(output.console, "print", tables.append)
    output.print_table(
        [{"node": "pve1", "status": "online"}, {"status": "offline", "node": "pve2"}]
    )
    names = [column for column in tables[0].columns if column.header == "NODE"]
    assert list(names[0].cells) == ["pve1", "pve2"]


@known_bug("check IDs before they reach a URL")
def test_id_cannot_point_at_something_else(run, fake):
    run("token", "delete", "dev@pve", "..")
    assert fake.calls == []
