# Churn e retenção em banda larga

Case de análise de cancelamentos em banda larga com **SQL (Azure SQL)** e **Power BI**: da base sintética ao relatório, com foco em como as regras de contagem e de classificação mudam o resultado.

> **Aviso:** todos os dados são 100% sintéticos, gerados por script. Nenhum dado, número ou tela de qualquer empresa real foi usado. Os resultados refletem parâmetros do gerador.

## O que o relatório responde
- Qual a retenção nas solicitações de cancelamento, e como ela varia por motivo, UF e canal?
- Quanto a retenção muda se a contagem for por solicitação, por serviço (SERVICE_ID) ou por titular (DOCUMENTO)?
- Qual o efeito de casos de risco registrados como cancelamento humano?

## Resultados em destaque (2026, até 26/11)
| Indicador | Valor |
|---|---|
| Solicitações | 2.187 |
| Churn | 974 |
| IR Solicitação | 55,46% |
| IR Serviço | 53,57% |
| IR Titular | 51,54% |

IR = 1 − CHURN / SOLICITAÇÕES, calculado em cada base de contagem.

## Veja o relatório
- [Relatório em PDF](docs/portfolio_churn_banda_larga_v2.pdf)
- <captura de uma ou duas páginas, opcional>

## Como foi construído
1. **Dados sintéticos:** gerados por script (pasta `geracao/`). <1 frase: período nov/2023 a nov/2026 e o que o gerador parametriza>
2. **Infraestrutura:** Azure SQL Database em France Central, com crédito de estudante. [Detalhes](docs/01_infraestrutura_azure.md)
3. **Modelo dimensional:** [documentação](docs/modelo_dimensional.md) e [dicionário de dados](docs/dicionario_de_dados.md)
4. **Relatório:** Power BI em modo Importação, conectado ao Azure SQL. Inclui uma aba de validação com conferência manual dos números.

## Estrutura do repositório
- `dados/`: <o que há aqui>
- `geracao/`: <o que há aqui>
- `docs/`: documentação e PDF do relatório

## Limites
- Os números dependem dos parâmetros do gerador e não representam nenhuma operação real.
- O Power BI se conecta ao banco com o mesmo login de criação. Em produção, o correto seria um usuário dedicado, somente leitura.
