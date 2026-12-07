"""Verify each recipe resolves in the portable copy that an app author will use."""

import os
from pathlib import Path
import subprocess
import sys


def main(skill):
    script = skill / "scripts/screen_recipe.py"
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}

    def output(*args):
        return subprocess.check_output(
            [sys.executable, "-B", str(script), *args], env=env, encoding="utf8"
        )

    rows = output().splitlines()
    expected = dict(
        directory="DirectorySearch",
        shell="PageHost",
        settings="SwitchRow",
        choice="ChoicePage",
        status="HeroCard",
        instrument="FamilySlider",
        motion="ActionSymbol",
        statistics="StatGrid",
        action="FamilyButton",
        loading="LoadHost",
    )
    assert {row.split()[0] for row in rows} == expected.keys()
    for name, component in expected.items():
        source, kotlin = (
            output(name).split("## Kotlin example\n\n", 1)[1].split("\n\n```kotlin\n")
        )
        path, line = source.rsplit(":", 1)
        assert (skill / path).is_file() and int(line) > 0
        assert component in kotlin, name
        print(f"{name}: {source}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
