"""Configurable options for the Banff package."""
from banff._common.src.config._options import (
    JoinBackend,
)
from banff._common.src.config._options import (
    options as common_options,
)


class BanffOptions:
    """Configurable options for the Banff package."""

    # Expose common options here
    @property
    def join_backend(self) -> JoinBackend:
        """Implementation used for joining tables."""
        return common_options.join_backend

    @join_backend.setter
    def join_backend(self, value: str | JoinBackend) -> None:
        common_options.join_backend = value

    # Add Banff-specific options here

    def __str__(self) -> str:
        return (
            f"{common_options}"
        )


options = BanffOptions()
common_options.set_proxy_reference(options)
