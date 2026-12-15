# Changelog

Todas as mudanças relevantes deste projeto serão registradas neste arquivo.

O formato segue o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adota o [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não publicado]

> Consolidado e pronto para lançamento da versão `1.0.0`.

### Adicionado

- **Adapters declarativos (`src/analisador/adapters/`):** suporte verificado para **Mercado Livre** (`mercado_livre`, PT/ES/EN) e **Amazon Seller Central Brasil** (`amazon`, Relatório de Todos os Pedidos — ref. `200547170`), além do modo genérico com sugestão automática de mapeamento.
- **Ingestão em memória (`src/analisador/ingestion/`):** suporte a `.csv`, `.tsv`, `.txt` (tabulado) e `.xlsx` (com seleção explícita de aba), detecção de encoding (`UTF-8`, `UTF-8` com BOM, `UTF-16`, `cp1252`/`Latin-1`), separador (`,`, `;`, `\t`) e linha de cabeçalho com pré-metadados.
- **Validação e normalização (`src/analisador/validation/`, `src/analisador/normalization/`):** pontuação de similaridade, trava explícita via `ensure_can_generate_dashboard`, parsers vetorizados de moeda BRL/US em centavos inteiros (`int64`), datas BR/ISO/extenso convertidas para `America/Sao_Paulo`, descarte automático de colunas com dados pessoais, relatório de qualidade com outliers (IQR) e transparência da origem da receita líquida (`NetRevenueSource`).
- **Biblioteca analítica (`src/analisador/analytics/`):** KPIs gerais e filtrados, comparação com período anterior equivalente, distribuição de status, séries temporais (diária, semanal e mensal), ranking de produtos, Curva ABC, **raio-X financeiro** (`diagnostics.py`), **radar de margem e cancelamento por produto** e **padrões por dia da semana e hora** (`patterns.py`).
- **Exportação em memória (`src/analisador/export/`):** CSV canônico com BOM opcional e workbook Excel formatado com seis abas (`Resumo KPIs`, `Série Temporal`, `Top Produtos`, `Curva ABC`, `Status e Qualidade` e `Diagnóstico Financeiro`).
- **Interface multipágina Streamlit (`app.py`, `src/analisador/ui/`):** páginas `Analisar`, `Formatos suportados`, `Como exportar` e `Sobre`; barra lateral em tom frio (`#13263E` no modo claro / `#081120` no modo escuro) com alternador **Modo escuro** integrado (`src/analisador/ui/theme.py`); painel organizado em quatro abas (`Visão geral`, `Financeiro e horários`, `Produtos e Curva ABC`, `Qualidade e exportação`); gráfico de Pareto em eixo duplo (corte de 80%); e amostras sintéticas em um clique em `samples/` (`exemplo_mercado_livre.xlsx`, `exemplo_amazon_pedidos.txt` e `exemplo_generico.csv`).
- **Deploy, desempenho e qualidade:** publicação no Streamlit Community Cloud (`https://dashboardmaker.streamlit.app/`) com `requirements.txt` fixado e `runtime.txt` (`python-3.12`), script de benchmark sintético até 200.000 linhas (`scripts/benchmark_desempenho.py`), checklist de cinco cenários de erro (`docs/checklist-cenarios-erro.md`), regressão de privacidade/logs (`tests/unit/test_privacy_and_logs.py`), `pre-commit` e CI no GitHub Actions.
- **Documentação:** `README.md` direto com captura atualizada (`docs/assets/dashboard.png`), `docs/arquitetura.md`, `docs/formatos-suportados.md`, `docs/como-adicionar-adapter.md` e `CONTRIBUTING.md`.

### Alterado

- `app.py` carrega `src/` diretamente em `sys.path` e `requirements.txt` mantém apenas dependências de execução (sem `-e .`), garantindo redeploy limpo no Streamlit Community Cloud.
- Agregações vetorizadas em `analytics/`, compactação de tipos em `normalization/dtypes.py` e cache limitado por sessão em `ui/services.py` (`build_dashboard_cache_key`).
- Página `Sobre` simplificada, mantendo apenas visão geral, privacidade e limites operacionais.
