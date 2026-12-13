"""Declarative marketplace adapters and header normalization utilities."""

from analisador.adapters.amazon import AMAZON_ADAPTER
from analisador.adapters.base import (
    MarketplaceAdapter,
    normalize_header,
    normalize_status,
)
from analisador.adapters.mercado_livre import MERCADO_LIVRE_ADAPTER
from analisador.adapters.registry import (
    REGISTERED_ADAPTERS,
    get_adapter,
    has_adapter,
    list_adapters,
)

__all__ = [
    "AMAZON_ADAPTER",
    "MERCADO_LIVRE_ADAPTER",
    "REGISTERED_ADAPTERS",
    "MarketplaceAdapter",
    "get_adapter",
    "has_adapter",
    "list_adapters",
    "normalize_header",
    "normalize_status",
]
