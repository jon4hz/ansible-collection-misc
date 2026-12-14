# umbriel_shaders

Install a set of shader effects for the Umbriel compositor.

Copies the effects below to `~/.config/umbriel/shaders` of every user in
`umbriel_shaders_users`:

| Effect | Path below `shaders/` | Kind | Description |
|--------|-----------------------|------|-------------|
| `sharing` | `sharing` | screen | Red glow along the edges of an output, as a "this screen is shared" marker. |
| `tv-glitch` | `community/animation/tv-glitch` | animation | TV Glitch from [community-umbriel-shaders](https://github.com/noctalia-dev/community-umbriel-shaders), a port of the Burn-My-Windows effect. GPL-3.0-or-later, the license notice is installed next to it. |

Installing an effect does not enable it. Include its `effect.toml` in the
Umbriel config and select the preset, for example with the `umbriel` role of
the `jon4hz.noctalia` collection:

```yaml
umbriel_config:
  include:
    files:
      - /usr/share/umbriel/config.toml
      - /home/cyclops/.config/umbriel/shaders/sharing/effect.toml
  effects:
    screen_cast: sharing
```

Run this role before the one that writes the Umbriel config: validating the
config fails while an included file is missing.

The role does not install Umbriel and does not remove effects that it no
longer ships.

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/umbriel_shaders/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    umbriel_shaders_users:
      - cyclops
      - storm
  tasks:
    - name: Run the umbriel_shaders role
      ansible.builtin.include_role:
        name: jon4hz.misc.umbriel_shaders
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Users to install the shaders for, they must already exist
umbriel_shaders_users: []
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.misc.umbriel_shaders
```

## Requirements

The users in `umbriel_shaders_users` must exist.
