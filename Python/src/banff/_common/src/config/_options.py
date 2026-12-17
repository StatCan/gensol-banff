"""Configurable options for common code."""
from enum import Enum


class JoinBackend(Enum):
    """Join implementation to use in `join_arrow_tables()` function."""

    PYARROW = "pyarrow"
    DUCKDB = "duckdb"


class CommonOptions:
    """Configurable options used by common code or its consumers."""

    def __init__(self):
        self._join_backend = JoinBackend.PYARROW
        self._proxy_ref = None

    def set_proxy_reference(self, ref) -> None:
        self._proxy_ref = ref

    @property
    def join_backend(self) -> JoinBackend:
        return self._join_backend

    @join_backend.setter
    def join_backend(self, value: str | JoinBackend) -> None:
        self._join_backend = JoinBackend(value)

    def _log_options(self) -> str:
        if self._proxy_ref is not None:
            return str(self._proxy_ref)
        return str(self)

    def __str__(self) -> str:
        return (
            f"join_backend={self.join_backend.value}"
        )


options = CommonOptions()
