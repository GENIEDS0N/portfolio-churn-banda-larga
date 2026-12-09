# Modelo dimensional - Case churn BL (100% sintetico)

Esquema `dw` no banco; no Power BI as tabelas aparecem como `dw dim_*` e `fato_solicitacoes` (vw_fato_solicitacoes).

## Tabelas e colunas
- dim_cliente: documento, segmento, qtd_servicos, perfil_servicos
- dim_data: data_key, data, ano, mes_num, mes_nome, ano_mes, ano_mes_ordem, trimestre
- dim_localidade: id_localidade, uf, cidade, tipo_cidade, regiao
- dim_motivo: motivo_key, motivo, grupo_motivo
- dim_servico: service_id, plano, plano_mbps, tecnologia, mensalidade, data_ativacao, data_cancelamento, status_servico
- dim_tipo: tipo_key, tipo, nome_tipo
- fato_solicitacoes (vw_fato_solicitacoes): id_solicitacao, data_solicitacao_key, data_fechamento_key, documento, service_id, id_localidade, motivo_key, tipo_registrado_key, tipo_corrigido_key, canal, flg_risco, flg_churn

## Relacoes (todas muitos-para-um, filtro em uma direcao)
| Fato | Dimensao | Ativa |
|---|---|---|
| service_id | dw dim_servico[service_id] | sim |
| id_localidade | dw dim_localidade[id_localidade] | sim |
| motivo_key | dw dim_motivo[motivo_key] | sim |
| documento | dw dim_cliente[documento] | sim |
| tipo_corrigido_key | dw dim_tipo[tipo_key] | sim |
| tipo_registrado_key | dw dim_tipo[tipo_key] | nao (USERELATIONSHIP) |
| data_solicitacao_key | dw dim_data[data_key] | sim |
| data_fechamento_key | dw dim_data[data_key] | nao |

## Medidas
- Solicitacoes = COUNTROWS(fato_solicitacoes)
- Churn = CALCULATE(COUNTROWS(fato_solicitacoes), flg_churn = 1)
- IR Solicitacao = DIVIDE([Solicitacoes] - [Churn], [Solicitacoes])
- Servicos = DISTINCTCOUNT(service_id); Servicos Churn = idem com flg_churn = 1; IR Servico = DIVIDE(Servicos - Servicos Churn, Servicos)
- Titulares = DISTINCTCOUNT(documento); Titulares Churn = idem com flg_churn = 1; IR Titular = DIVIDE(Titulares - Titulares Churn, Titulares)
- IR Solicitacao Mes Anterior = CALCULATE([IR Solicitacao], DATEADD(dim_data[data], -1, MONTH))
- Variacao IR (p.p.) = (IR atual - IR mes anterior) * 100
- Solicitacoes Registrado = CALCULATE([Solicitacoes], USERELATIONSHIP(tipo_registrado_key, dim_tipo[tipo_key]))
- Dados ate = data maxima da fato, sem filtros

## Validacoes (todos os anos)
Solicitacoes 7.000; churn 3.173; IR solicitacao 54,67%; IR servico 49,19%; IR titular 44,56%.
