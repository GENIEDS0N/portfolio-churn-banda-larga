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
- **Assinatura:** Azure for Students (crédito de US$ 100, válido por 12 meses,
  sem cartão de crédito). Não há cobrança em cartão: o consumo sai do crédito.
- **Consumo estimado:** <valor consumido até aqui, visto em Cost Management +
  Billing> de US$ 100. O banco foi configurado como <serverless com pausa
  automática / outro>, para consumir só durante a carga e as consultas.
- **Controle de custo:** acompanhei o saldo do crédito pelo portal e <criei um
  alerta de orçamento, se criou>.
- **Encerramento:** ao terminar o projeto, excluir o grupo de recursos remove
  servidor e banco e interrompe qualquer consumo de crédito.
- **Impacto no portfólio:** o relatório publicado usa arquivos CSV, então não
  depende do servidor continuar ativo depois do encerramento ou do fim do crédito.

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

-Limitação conhecida: neste laboratório o Power BI se conecta com o mesmo
  login usado na criação do banco. Em produção, o correto é um usuário
  dedicado, somente leitura (por exemplo, com a função db_datareader), e sem
  permissão de escrita ou de administração. Não foi criado aqui porque o foco
  do projeto é o relatório.

## Próximo passo
→ [02 · Geração e carga de dados](02_geracao_e_carga.md)
