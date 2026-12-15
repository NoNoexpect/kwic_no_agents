"""The kernel only manages extension registration and execution."""
from collections.abc import Callable, Iterable

Lines = Iterable[str]
Extension = Callable[[Lines], Lines]


class Kernel:
    def __init__(self):
        self._steps: list[Extension] = []

    def mount(self, step: Extension) -> None:
        self._steps.append(step)

    def run(self) -> None:
        lines: Lines = ()
        for step in self._steps:
            lines = step(lines)
