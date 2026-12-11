# 01 · Infraestrutura no Azure

> Todos os dados são sintéticos. Nomes de servidor, usuários e IPs foram
> substituídos por marcadores (<SERVIDOR>, <USUARIO>, <MEU_IP>).

## Objetivo
Criar um banco SQL na nuvem para receber a base sintética de cancelamentos
e servir de origem ao relatório Power BI.

## Visão geral
| Item | Escolha | Motivo |
|---|---|---|
| Serviço | Azure SQL Database (banco único) | <preencher> |
| Região | France Central | Região liberada para o meu Tenant (ver "Problemas encontrados") |
| Nível de preço | <serverless / básico / outro> | <custo vs. necessidade> |
| Autenticação | <SQL / Entra ID> | <preencher> |

## Passo a passo
1. **Grupo de recursos:** <nome genérico, ex.: rg-churn-portfolio>
2. **Servidor lógico:** criação na região France Central, tipo de login
3. **Banco de dados:** nome (<nome_do_banco>), nível de preço, pausa automática
4. **Rede e firewall:** regra de IP no servidor para o meu computador (<MEU_IP>);
   por que o acesso é bloqueado por padrão
5. **Primeira conexão:** cliente usado (<SSMS / Azure Data Studio>), teste com `SELECT 1;`
6. **Esquemas e usuário de leitura:** <se criou um login só para o Power BI>

## Segurança
- Nenhuma credencial neste repositório.
- Acesso restrito por regra de IP; regra removida/atualizada quando o IP muda.
- <usuário de leitura para o Power BI, se houver>

## Custo e encerramento
- Estimativa: <valor/mês ou "dentro do crédito gratuito">
- Para encerrar: excluir o grupo de recursos remove servidor e banco.

## Problemas encontrados
- **Seleção da região do servidor:** o Tenant a que tenho acesso limitou as regiões
  disponíveis, e o servidor foi criado em France Central. Como o servidor fica preso
  à região escolhida, trocar depois exige recriar o servidor e recarregar os dados.
  Recomendação: verificar as regiões disponíveis para a assinatura antes de criar o
  servidor e avaliar se a região pode afetar o projeto:
  - Latência: a distância entre o Brasil e a França aumenta o tempo de resposta,
    perceptível sobretudo na carga dos dados e nas atualizações. Com o Power BI em
    modo Importação, os dados ficam dentro do arquivo .pbix, então o uso do relatório
    não depende dessa latência.
  - Custo e nível de preço: confirmar se o nível desejado está disponível na região.
  - Dados: como são 100% sintéticos, a localização não gera questão de
    residência de dados.
- <ex.: erro de conexão por firewall; como resolveu — preencher se houver>

## Próximo passo
→ [02 · Geração e carga de dados](02_geracao_e_carga.md)
