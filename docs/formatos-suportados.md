# Formatos suportados

Os adapters integrados são **compatíveis com exportações observadas** nas centrais de vendedores das plataformas listadas abaixo. Eles não representam uma especificação oficial das plataformas, que podem alterar nomes de colunas sem aviso prévio.

Antes da comparação com cada adapter, todos os cabeçalhos passam por normalização (minúsculas, remoção de acentos, substituição de pontuação por espaços e remoção de espaços excedentes).

## Mercado Livre (`mercado_livre`)

- **Nível de suporte:** Verificado (calibrado com exportações reais em português e espanhol)
- **Tipo de relatório:** Relatório de vendas
- **Data da observação:** `2026-11-23`
- **Compatibilidade:** Exportações de vendas do Mercado Livre e Mercado Libre em português, espanhol e inglês.

### Colunas aceitas

| Campo canônico | Obrigatório | Aliases observados (PT / ES / EN) |
|---|---|---|
| `order_date` | Sim | `Data da venda`, `Fecha de venta`, `Sale Date` |
| `product_name` | Sim | `Título do anúncio`, `Título de la publicación`, `Listing Title`, `Item Title` |
| `quantity` | Sim | `Unidades`, `Units` |
| `gross_revenue` | Sim | `Receita por produtos`, `Receita por produtos (BRL)`, `Valor do produto`, `Ingresos por productos`, `Valor del producto`, `Monto total`, `Product Revenue`, `Revenue` |
| `order_id` | Não | `N.º de venda`, `Nº de venda`, `N° de venda`, `Número da venda`, `ID da venda`, `N.º de venta`, `Nº de venta`, `N° de venta`, `Número de venta`, `ID de venta`, `Sale Number`, `Order Number` |
| `status` | Não | `Estado`, `Status da venda`, `Estado de la venta`, `Status`, `Sale Status` |
| `sku` | Não | `SKU`, `Código SKU` |
| `unit_price` | Não | `Preço unitário de venda do anúncio (BRL)`, `Preço unitário de venda do anúncio`, `Preço unitário`, `Precio unitario de venta de la publicación`, `Precio unitario`, `Unit Price` |
| `fees` | Não | `Tarifa de venda e impostos`, `Tarifa de venda`, `Tarifa`, `Cargo por venta e impuestos`, `Cargo por venta`, `Comisión`, `Selling Fee and Taxes`, `Selling Fee` |
| `shipping_cost` | Não | `Tarifas de envio`, `Tarifa de envio`, `Custo de envio`, `Costos de envío`, `Tarifas de envío`, `Costo de envío`, `Shipping Cost`, `Shipping Fee` |
| `net_revenue` | Não | `Total (BRL)`, `Valor líquido`, `Total líquido`, `Total`, `Monto recibido`, `Monto neto`, `Net Revenue`, `Total Received` |

### Status mapeados

- `concluido`: `Entregue`, `Venda entregue`, `Concluída`, `Concluído`, `Acreditada`, `Entregada`, `Completada`, `Pagada`, `Delivered`, `Completed`
- `cancelado`: `Cancelada`, `Cancelado`, `Cancelada pelo comprador`, `Cancelada pelo vendedor`, `Anulada`, `Cancelled`, `Canceled`
- `devolvido`: `Devolvida`, `Devolvido`, `Em devolução`, `Devuelta`, `En devolución`, `Reembolsada`, `Returned`, `Refunded`
- `em_andamento`: `A combinar`, `A caminho`, `Em trânsito`, `Em preparação`, `Etiqueta pronta`, `Pendente`, `En camino`, `En preparación`, `Pendiente`, `In Transit`, `Pending`, `Processing`

## Amazon (`amazon`)

- **Nível de suporte:** Verificado (baseado na especificação de campos do **Relatório de Todos os Pedidos** do Amazon Seller Central Brasil — [ref. `200547170`](https://sellercentral.amazon.com.br/help/hub/reference/external/200547170))
- **Tipo de relatório:** Relatório de todos os pedidos (`GET_FLAT_FILE_ALL_ORDERS_DATA_BY_ORDER_DATE_GENERAL`)
- **Formatos de arquivo:** `.txt` ou `.tsv` tabulado (nativo do Seller Central), além de `.csv` e `.xlsx`.
- **Data da observação:** `2026-12-13`
- **Precisão numérica e datas:** detecção automática de decimal US (`129.90`, nativo `.txt`/`.tsv`) ou BR (`129,90`, comum ao reexportar no Excel) e datas ISO-8601 convertidas para `America/Sao_Paulo`.
- **Observação sobre receita líquida, frete e cancelados:** nesse relatório, `item-price` já representa o valor total pago pela quantidade da linha (não unitário), e linhas canceladas com `quantity = 0` ou `item-price` vazio são contabilizadas com segurança como linhas ignoradas no relatório de qualidade. Já `shipping-price` é o frete pago pelo comprador e não há colunas de tarifa/comissão do vendedor — por isso `fees`, `shipping_cost` e `net_revenue` permanecem indisponíveis (`NetRevenueSource.UNAVAILABLE`) em vez de deduzir valores incorretos. Colunas pessoais como `cpf` são descartadas automaticamente na normalização.

### Colunas aceitas

| Campo canônico | Obrigatório | Aliases aceitos (EN / PT / ES) |
|---|---|---|
| `order_date` | Sim | `purchase-date`, `Data da compra`, `Fecha de compra`, `Purchase Date` |
| `product_name` | Sim | `product-name`, `Nome do produto`, `Nombre del producto`, `Product Name` |
| `quantity` | Sim | `quantity`, `quantity-purchased`, `Quantidade`, `Quantidade comprada`, `Quantity`, `Quantity Purchased` |
| `gross_revenue` | Sim | `item-price`, `Preço do item`, `Precio del artículo`, `Item Price` |
| `order_id` | Não | `amazon-order-id`, `order-id`, `merchant-order-id`, `ID do pedido da Amazon`, `Número do pedido`, `Amazon Order ID` |
| `status` | Não | `order-status`, `item-status`, `Status do pedido`, `Status do item`, `Estado del pedido`, `Order Status` |
| `sku` | Não | `sku`, `merchant-sku`, `SKU`, `Código SKU` |

### Status mapeados

- `concluido`: `Shipped`, `Enviado`, `Entregue`, `Delivered`
- `cancelado`: `Cancelled`, `Canceled`, `Cancelado`, `Cancelada`
- `devolvido`: `Returned`, `Refunded`, `Devolvido`, `Reembolsado`
- `em_andamento`: `Unshipped`, `Pending`, `PendingAvailability`, `PartiallyShipped`, `Partially Shipped`, `InvoiceUnconfirmed`, `Shipping`, `Não enviado`, `Pendente`, `Parcialmente enviado`

## Modo CSV / TSV / TXT / XLSX genérico (`generico`)

Qualquer planilha tabular que não siga um formato conhecido pode ser utilizada no modo genérico por meio do mapeamento manual de colunas. Esse modo funciona de maneira independente dos adapters acima e exige apenas data, produto, quantidade e um campo de valor (`gross_revenue` ou `unit_price`).
