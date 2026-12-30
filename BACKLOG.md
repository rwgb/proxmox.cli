# Backlog

One ranked list. New work comes from the top; new ideas go in at the rank they deserve, not
straight into code. The number is only the current rank, so refer to an item by its name.
Sizes: S is an evening or less, M is a few evenings, L is a project.

Items marked *(tested)* have a test in `tests/test_commands.py` that is expected to fail until the
bug is fixed.

| Rank | Item | Why | Size |
|------|------|-----|------|
| 1 | **Make failures fail.** Exit 1 and write the error to stderr when a command fails. *(tested)* | Every failed command exits 0. A script that stops a guest, or revokes someone's token, carries on as if it worked. One shared error handler replaces more than 50 copied `except` blocks, and later items build on it. | S |
| 2 | **Verify TLS by default**, with a `ca_cert` option for private certificates and a warning when checks are off. *(tested)* | With no config file, certificate checks are off without a word, so anyone in the network path can collect the password. The README, API guide and example config all recommend `verify_ssl: false` too. This breaks self-signed setups, so it needs the option, a clear error and a minor release. Needs proxmoxer 2.2 or later. | M |
| 3 | **Fix `vm create`.** Send the disk size as a bare number of GiB, and give `--iso` its own storage option. *(tested)* | Proxmox's syntax is `STORAGE:SIZE_IN_GiB`, but the command sends `local-lvm:32G`. It also looks for the ISO on the disk's storage, and LVM storage can't hold ISOs. | S |
| 4 | **Protect credentials.** Prompts, environment variables, token options, a warning when others can read the config file, and saved credentials used only with the saved host. *(tested in part)* | Passwords passed as options land in shell history and process lists, and `user set-password` accepts nothing else. `--host` alone sends the saved password to whatever host is typed. A saved token silently replaces `--password`. | M |
| 5 | **Check IDs before they reach a URL.** Reject empty values, `.`, `..`, `/`, `?`, `#` and `%`; make guest IDs numbers. *(tested)* | IDs go into the API path unchecked, so a crafted one can point a delete at a different object. It matters once a script passes in names it didn't choose. | S |
| 6 | **Fix the output formats.** Real YAML and plain text, table columns matched by name, and `output.format` from the config file. *(tested)* | YAML and plain both print a table. Tables fill cells by position, so rows whose fields differ show values under the wrong header. `vm status`, `node status`, start and stop have no JSON. Server text should also be escaped before it is styled. | M |
| 7 | **Catch up with Proxmox VE 9.** Drop `--maxfiles` and GlusterFS, send `confirmation-password` when changing a password, and list templates on Btrfs and CephFS. | Version 8 lost support in August 2026. Version 9 removed `maxfiles` and GlusterFS. | S |
| 8 | **Wait for tasks.** Follow the task Proxmox returns and report its real result, with `--no-wait`. | Start, stop, clone, create and download report success as soon as the request is accepted. `vm clone --start` sleeps two seconds and hopes, `--start` prints two JSON documents, and a clone without `--full` is always called linked. | M |
| 9 | **Say which node a guest is on, and which nodes were skipped.** | Templates show their node as `unknown`, and an unreachable node's guests vanish from `vm list` without a word. | S |
| 10 | **Confirm before deleting**, with `--yes` for scripts. | User, group, role, token and pool deletes act at once. | S |
| 11 | **Turn on CodeQL** and require it for `main`. | A free check for security mistakes in Python and in the workflows. | S |
| 12 | **Support more than directory storage**, or say plainly that nothing else works. | `storage create --type nfs` has no way to give a server or export, though the docs list NFS. | M |
| 13 | **Backups.** Make `backup list` work, then create and restore. | `backup list` only prints "not yet implemented". | M |
| 14 | **Finish the guest lifecycle.** Shut down, reboot, delete, snapshot and migrate. | The README promises full container lifecycle management, but a guest can only be created, started and hard-stopped. Needs "wait for tasks" and "confirm before deleting" first. | L |
| 15 | **Test against a throwaway Proxmox VE 9**, in a nested VM. | The test suite uses a stand-in, so it can't notice when Proxmox changes. | L |
| 16 | **Tidy the docs.** Remove the old CI failure write-ups, `ACT_SETUP_COMPLETE.md` and the loose release notes; update `docs/ACT.md` and `scripts/run-actions.sh`; correct `examples/`; stop recommending `--no-privsep` in `docs/IAM.md`. | Over 1,000 lines describe problems already fixed, and some examples show settings that do nothing. | S |
| 17 | **Type hints on every command**, then turn on `disallow_untyped_defs`. | mypy can only check what is annotated. | M |
