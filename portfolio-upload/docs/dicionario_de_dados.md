# Dicionário de dados - Case churn BL (100% sintético, sem dados da TIM)
Período: 01/11/2023 a 30/11/2026. Seed fixa 20261207. Todos os registros fechados (sem intradia).

## clientes.csv (20.000 titulares)
documento (chave, DOC000001...), id_localidade, segmento (Residencial/Pequena empresa)

## servicos.csv (~25,6 mil)
service_id (chave), documento, plano, mensalidade (R$ fictício), tecnologia (Fibra/Radio), data_ativacao, data_cancelamento (preenchida se houve churn)

## localidades.csv (81)
id_localidade, uf, cidade, tipo_cidade (Capital/Metropolitana). 27 capitais + 2 cidades metropolitanas cada.

## solicitacoes_raw.csv (7.000 solicitações + 84 duplicatas)
id_solicitacao, documento, service_id, data_solicitacao, tipo_registrado (HUMANO/AUTOMATICO/RISCO),
sinalizador_risco (S = caso de risco real, mesmo se registrado como HUMANO), canal, motivo, desfecho (RETIDO/CANCELADO), data_fechamento

## Armadilhas intencionais (tratar em SQL)
1. 84 linhas duplicadas por id_solicitacao.
2. motivo com caixa alta, espaço sobrando e ~1% nulo.
3. ~8% do HUMANO registrado tem sinalizador_risco = S (risco lançado como humano).
4. Pares de solicitações do mesmo documento no mesmo dia (titular x serviço).

## Regras
IR = 1 - CHURN / SOLICITAÇÕES. Contar por DOCUMENTO (titular) e por SERVICE_ID (serviço).
