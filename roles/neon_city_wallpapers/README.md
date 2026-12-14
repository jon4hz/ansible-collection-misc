# neon_city_wallpapers

Install the Neon City wallpapers.

Copies the five Neon City wallpapers to `~/Pictures/wallpaper/neon-city` of
every user in `neon_city_wallpapers_users`. The pictures are from
[Aspekt12/my-arch-rice](https://github.com/Aspekt12/my-arch-rice/tree/main/wallpapers).

The role does not select the wallpapers anywhere. Point the shell at the
directory, for example with the `noctalia` role of the `jon4hz.noctalia`
collection:

```yaml
noctalia_config:
  wallpaper:
    directory: /home/cyclops/Pictures/wallpaper/neon-city
```

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/neon_city_wallpapers/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    neon_city_wallpapers_users:
      - cyclops
      - storm
  tasks:
    - name: Run the neon_city_wallpapers role
      ansible.builtin.include_role:
        name: jon4hz.misc.neon_city_wallpapers
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Users to install the wallpapers for, they must already exist
neon_city_wallpapers_users: []

# Directory for the wallpapers, relative to the home of each user
neon_city_wallpapers_dir: Pictures/wallpaper/neon-city
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.misc.neon_city_wallpapers
```

## Requirements

The users in `neon_city_wallpapers_users` must exist.
