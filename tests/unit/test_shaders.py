"""Checks on the effects the umbriel_shaders role ships."""

import tomllib
from pathlib import Path


SHADERS = Path(__file__).parents[2] / "roles/umbriel_shaders/files/shaders"


def test_every_effect_has_its_shader() -> None:
    """Each effect.toml parses and names a shader file that sits next to it."""
    effects = list(SHADERS.rglob("effect.toml"))
    assert effects
    for effect in effects:
        presets = tomllib.loads(effect.read_text())["effects"]["preset"]
        for preset in presets.values():
            assert (effect.parent / preset["shader"]).is_file()
