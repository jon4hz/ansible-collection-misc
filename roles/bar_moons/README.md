# bar_moons

Install the Bar Moons font, half circles for prompt-style bar segments.

Copies `BarMoons.ttf` to `~/.local/share/fonts` of every user in
`bar_moons_users`. The font holds three glyphs, each exactly one line tall:

| Codepoint | Glyph |
|-----------|-------|
| `U+E0B4` | half disc, flat side left, bulging right |
| `U+E0B6` | half disc, flat side right, bulging left |
| `U+E0C0` | block with a half disc cut out of its left side, the inverse of `U+E0B4` |

They are meant as the ends of flat bar segments in the
[Noctalia](https://noctalia.dev) shell, which can only draw capsules that are
round on both sides. Use them in a `text` widget:

```yaml
noctalia_config:
  widget:
    segment_end:
      type: text
      font_family: Bar Moons
      font_scale: 2.0 # 28px, the height of a bar segment
      text: "\uE0B4"
      color: primary
```

The font has no descent, so the glyphs sit on whole pixels at every monitor
scale. Noctalia reads fonts at startup only, a newly installed font shows up
after the next login.

The font is built by [files/mkfont.py](./files/mkfont.py). After changing the
script, rebuild it:

```sh
cd roles/bar_moons/files
uv run --no-project --with fonttools python mkfont.py BarMoons.ttf
```

The role is idempotent.

## Example Playbook

As this role is tested via Molecule one can use [that
playbook](../../extensions/molecule/bar_moons/converge.yml) as a starting
point:

```yaml
---
- name: Converge
  hosts: all
  become: true
  gather_facts: true
  vars:
    bar_moons_users:
      - cyclops
      - storm
  tasks:
    - name: Run the bar_moons role
      ansible.builtin.include_role:
        name: jon4hz.misc.bar_moons
```

## Role Variables

The default variables are defined in [defaults/main.yml](./defaults/main.yml):

```yaml
# Users to install the font for, they must already exist
bar_moons_users: []
```

Another option is to use `ansible-doc` to read the argument specification:

```sh
ansible-doc --type role jon4hz.misc.bar_moons
```

## Requirements

The users in `bar_moons_users` must exist.
