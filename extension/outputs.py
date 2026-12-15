from pathlib import Path

from core import Extension, Lines


def file_output(path: Path) -> Extension:
    def write(lines: Lines) -> Lines:
        with path.open("w", encoding="utf-8", newline="\n") as target:
            for line in lines:
                target.write(line + "\n")
        return ()

    return write
