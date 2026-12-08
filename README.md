# Churn e retenção em banda larga (case com dados sintéticos)

Case de análise de cancelamentos em banda larga, construído com SQL Server (Azure SQL) e Power BI.

**Aviso:** todos os dados deste repositório são 100% sintéticos, gerados por script. Nenhum dado, número ou tela de qualquer empresa real foi usado.

## Objetivo
Medir a retenção em solicitações de cancelamento e mostrar como regras de contagem e de classificação mudam o resultado.

## Conceitos
- Solicitações de cancelamento: humano, automático e risco.
- Taxa de retenção: IR = 1 - CHURN / SOLICITAÇÕES.
- Contagem por titular (DOCUMENTO) versus por serviço (SERVICE_ID).
- Casos de risco registrados como cancelamento humano.

## Status
Em construção. Previsto: base sintética, tratamento em SQL, modelo dimensional, relatório Power BI, insights e limites.

## Limites
Os resultados refletem parâmetros definidos no gerador e não representam nenhuma operação real.
