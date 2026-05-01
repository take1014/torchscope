from __future__ import annotations

from contextlib import AbstractContextManager
from dataclasses import dataclass
from typing import Self


@dataclass(slots=True)
class TraceSession(AbstractContextManager["TraceSession"]):
    enabled: bool = True

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        return None


def trace() -> TraceSession:
    return TraceSession()