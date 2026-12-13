"""Declarative adapter for Amazon Seller Central All Orders Reports (ref. 200547170)."""

from typing import Final

from analisador.adapters.base import MarketplaceAdapter
from analisador.core.config import MEDIUM_CONFIDENCE_THRESHOLD
from analisador.core.enums import (
    AdapterSupportTier,
    CanonicalField,
    DecimalStyle,
    Marketplace,
    OrderStatus,
)

AMAZON_ADAPTER: Final[MarketplaceAdapter] = MarketplaceAdapter(
    key=Marketplace.AMAZON,
    display_name="Amazon",
    report_type="Relatório de todos os pedidos",
    observed_at="2026-12-13",
    compatibility_note=(
        "Compatível com exportações observadas do Relatório de Todos os Pedidos do "
        "Amazon Seller Central Brasil (referência 200547170), em arquivo .txt/.tsv "
        "tabulado, .csv ou .xlsx. Não representa especificação oficial da plataforma. "
        "Esse relatório não inclui tarifas de comissão nem custo de envio do vendedor, "
        "portanto a receita líquida fica indisponível."
    ),
    required_fields={
        CanonicalField.ORDER_DATE: (
            "purchase-date",
            "Data da compra",
            "Fecha de compra",
            "Purchase Date",
        ),
        CanonicalField.PRODUCT_NAME: (
            "product-name",
            "Nome do produto",
            "Nombre del producto",
            "Product Name",
        ),
        CanonicalField.QUANTITY: (
            "quantity",
            "quantity-purchased",
            "Quantidade",
            "Quantidade comprada",
            "Quantity",
            "Quantity Purchased",
        ),
        CanonicalField.GROSS_REVENUE: (
            "item-price",
            "Preço do item",
            "Precio del artículo",
            "Item Price",
        ),
    },
    optional_fields={
        CanonicalField.ORDER_ID: (
            "amazon-order-id",
            "order-id",
            "merchant-order-id",
            "ID do pedido da Amazon",
            "Número do pedido",
            "Amazon Order ID",
        ),
        CanonicalField.STATUS: (
            "order-status",
            "item-status",
            "Status do pedido",
            "Status do item",
            "Estado del pedido",
            "Order Status",
        ),
        CanonicalField.SKU: (
            "sku",
            "merchant-sku",
            "SKU",
            "Código SKU",
        ),
    },
    status_map={
        "shipped": OrderStatus.COMPLETED,
        "enviado": OrderStatus.COMPLETED,
        "entregue": OrderStatus.COMPLETED,
        "delivered": OrderStatus.COMPLETED,
        "cancelled": OrderStatus.CANCELLED,
        "canceled": OrderStatus.CANCELLED,
        "cancelado": OrderStatus.CANCELLED,
        "cancelada": OrderStatus.CANCELLED,
        "returned": OrderStatus.RETURNED,
        "refunded": OrderStatus.RETURNED,
        "devolvido": OrderStatus.RETURNED,
        "reembolsado": OrderStatus.RETURNED,
        "unshipped": OrderStatus.IN_PROGRESS,
        "pending": OrderStatus.IN_PROGRESS,
        "pendingavailability": OrderStatus.IN_PROGRESS,
        "partiallyshipped": OrderStatus.IN_PROGRESS,
        "partially shipped": OrderStatus.IN_PROGRESS,
        "invoiceunconfirmed": OrderStatus.IN_PROGRESS,
        "shipping": OrderStatus.IN_PROGRESS,
        "não enviado": OrderStatus.IN_PROGRESS,
        "nao enviado": OrderStatus.IN_PROGRESS,
        "pendente": OrderStatus.IN_PROGRESS,
        "parcialmente enviado": OrderStatus.IN_PROGRESS,
    },
    date_formats=(
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
    ),
    decimal_style=DecimalStyle.AUTO,
    min_score=MEDIUM_CONFIDENCE_THRESHOLD,
    support_tier=AdapterSupportTier.VERIFIED,
)

__all__ = ["AMAZON_ADAPTER"]
