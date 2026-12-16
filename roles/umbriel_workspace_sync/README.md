# umbriel_workspace_sync

Install a script that switches the Umbriel workspace on all monitors at once.

Umbriel switches workspaces per monitor. This role installs
`umbriel-workspace-sync` to `~/.local/bin` of every user in
`umbriel_workspace_sync_users`, together with `jq`, which the script needs.
While the script runs, a workspace switch on one monitor moves all other
monitors to the same position.

The script also keeps the workspace lists of all monitors at the same length:
one empty workspace after the last one in use on any monitor. They grow and
shrink together, and an empty workspace in between stays, so positions never
shift. For this it overrides `output.<name>.workspaces` at runtime, also for
monitors without an `output` section. Do not set `workspaces` or
`min_workspaces` there yourself: Umbriel rejects the latter together with a
fixed count.

The role does not start the script. Start it with the session, for example
with the `umbriel` role of the `jon4hz.noctalia` collection:

```yaml
umbriel_config:
  general:
    autostart:
      - /home/cyclops/.local/bin/umbriel-workspace-sync
```

Autostart entries run at login only, and a running copy keeps the old
version until the next login.

The role does not install Umbriel.

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/umbriel_workspace_sync/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    umbriel_workspace_sync_users:
      - cyclops
      - storm
  tasks:
    - name: Run the umbriel_workspace_sync role
      ansible.builtin.include_role:
        name: jon4hz.misc.umbriel_workspace_sync
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Packages the script needs
umbriel_workspace_sync_packages:
  - jq

# Users to install the script for, they must already exist
umbriel_workspace_sync_users: []
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.misc.umbriel_workspace_sync
```

## Requirements

The users in `umbriel_workspace_sync_users` must exist.
