# Misc Collection

[![CI](https://github.com/jon4hz/ansible-collection-misc/actions/workflows/tests.yml/badge.svg)](https://github.com/jon4hz/ansible-collection-misc/actions/workflows/tests.yml)
[![Release jon4hz.misc](https://github.com/jon4hz/ansible-collection-misc/actions/workflows/release.yml/badge.svg)](https://github.com/jon4hz/ansible-collection-misc/actions/workflows/release.yml)


This repository contains the `jon4hz.misc` Ansible Collection: roles that fit nowhere else, are tied to my own machines, or are too hacky for a proper collection. Expect little polish.

<!--start requires_ansible-->
## Ansible version compatibility

This collection has been tested against the following Ansible versions: **>=2.15.0**.

Plugins and modules within a collection may be tested with only specific Ansible versions.
A collection may contain metadata that identifies these versions.
PEP440 is the schema used to describe the versions of Ansible.
<!--end requires_ansible-->

## External requirements

Some modules and plugins require external libraries. Please check the
requirements for each plugin or module you use in the documentation to find out
which requirements are needed.

## Included content

<!--start collection content-->
<!--end collection content-->

### Roles

| Role | Description |
|------|-------------|
| [jon4hz.misc.bar_moons](roles/bar_moons/README.md) | Install the Bar Moons font, half circles for prompt-style bar segments. |
| [jon4hz.misc.neon_city_wallpapers](roles/neon_city_wallpapers/README.md) | Install the Neon City wallpapers. |
| [jon4hz.misc.umbriel_shaders](roles/umbriel_shaders/README.md) | Install a set of shader effects for the Umbriel compositor. |
| [jon4hz.misc.umbriel_workspace_sync](roles/umbriel_workspace_sync/README.md) | Install a script that switches the Umbriel workspace on all monitors at once. |

The roles are tested on Arch Linux and Fedora 45.

### Example

```yaml
- name: Set up the desktop
  hosts: workstations
  become: true
  roles:
    - role: jon4hz.misc.umbriel_shaders
      vars:
        umbriel_shaders_users:
          - cyclops
    - role: jon4hz.misc.bar_moons
      vars:
        bar_moons_users:
          - cyclops
```

## Using this collection

```bash
    ansible-galaxy collection install jon4hz.misc
```

You can also include it in a `requirements.yml` file and install it via
`ansible-galaxy collection install -r requirements.yml` using the format:

```yaml
collections:
  - name: jon4hz.misc
```

To upgrade the collection to the latest available version, run the following
command:

```bash
ansible-galaxy collection install jon4hz.misc --upgrade
```

You can also install a specific version of the collection, for example, if you
need to downgrade when something is broken in the latest version (please report
an issue in this repository). Use the following syntax where `X.Y.Z` can be any
[available version](https://galaxy.ansible.com/jon4hz/misc):

```bash
ansible-galaxy collection install jon4hz.misc:==X.Y.Z
```

See
[Ansible Using Collections](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html)
for more details.

## Release notes

See the
[changelog](https://github.com/jon4hz/ansible-collection-misc/blob/main/CHANGELOG.rst).

## Roadmap

<!-- Optional. Include the roadmap for this collection, and the proposed release/versioning strategy so users can anticipate the upgrade/update cycle. -->

## More information

<!-- List out where the user can find additional information, such as working group meeting times, slack/matrix channels, or documentation for the product this collection automates. At a minimum, link to: -->

- [Ansible collection development forum](https://forum.ansible.com/c/project/collection-development/27)
- [Ansible User guide](https://docs.ansible.com/ansible/devel/user_guide/index.html)
- [Ansible Developer guide](https://docs.ansible.com/ansible/devel/dev_guide/index.html)
- [Ansible Collections Checklist](https://docs.ansible.com/ansible/devel/community/collection_contributors/collection_requirements.html)
- [Ansible Community code of conduct](https://docs.ansible.com/ansible/devel/community/code_of_conduct.html)
- [The Bullhorn (the Ansible Contributor newsletter)](https://docs.ansible.com/ansible/devel/community/communication.html#the-bullhorn)
- [News for Maintainers](https://forum.ansible.com/tag/news-for-maintainers)

## Licensing

GNU General Public License v3.0 or later.

See [LICENSE](https://www.gnu.org/licenses/gpl-3.0.txt) to see the full text.
