# 01 · Infraestrutura no Azure

> Todos os dados são sintéticos. Nomes de servidor, usuários e IPs foram
> omitidos deste documento.

## Objetivo
Criar um banco SQL na nuvem para receber a base sintética de cancelamentos
e servir de origem ao relatório Power BI.

## Visão geral
| Item | Escolha | Motivo |
|---|---|---|
| Serviço | Azure SQL Database (banco único) | Banco gerenciado, compatível com T-SQL e com o SSMS |
| Região | France Central | Região liberada para o meu Tenant (ver "Problemas encontrados") |
| Nível de preço | Serverless, General Purpose, Gen5 (GP_S_Gen5_2, até 2 vCores) | Computação que escala conforme o uso, em vez de capacidade fixa |
| Autenticação | Microsoft Entra ID | Login da conta do próprio Tenant, sem senha de banco para guardar |
| Cliente de conexão | SQL Server Management Studio (SSMS) | Consultas, criação dos esquemas e carga |

## Passo a passo
1. **Grupo de recursos:** um grupo dedicado ao projeto, para poder excluir tudo de uma vez no encerramento.
2. **Servidor lógico:** criado na região France Central, com autenticação Microsoft Entra.
3. **Banco de dados:** banco único no Azure SQL Database.
4. **Rede e firewall:** regra de IP no servidor para o meu computador; o acesso é bloqueado por padrão.
5. **Primeira conexão:** pelo SSMS, com um teste de conexão.
6. **Esquemas:** `raw`, `stg` e `dw`. Não foi criado usuário de leitura dedicado (ver "Problemas encontrados").

## Segurança
- Nenhuma credencial neste repositório.
- Acesso restrito por regra de IP; regra removida/atualizada quando o IP muda.

## Custo e encerramento
- **Assinatura:** Azure for Students (crédito de US$ 100, válido por 12 meses,
  sem cartão de crédito). Não há cobrança em cartão: o consumo sai do crédito.
- **Modelo de computação:** o banco usa o modelo serverless, que cobra pela computação usada e permite pausa automática em períodos sem atividade.
- **Controle de custo:** o saldo do crédito pode ser acompanhado no portal, em Cost Management + Billing.
- **Encerramento:** ao terminar o projeto, excluir o grupo de recursos remove
  servidor e banco e interrompe qualquer consumo de crédito.
- **Impacto no portfólio:** o PDF do relatório em `docs/` preserva o resultado e
  não depende do servidor continuar ativo depois do encerramento ou do fim do crédito.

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
- **Limitação conhecida:** neste laboratório o Power BI se conecta com o mesmo
  login usado na criação do banco. Em produção, o correto é um usuário
  dedicado, somente leitura (por exemplo, com a função db_datareader), e sem
  permissão de escrita ou de administração. Não foi criado aqui porque o foco
  do projeto é o relatório.

## Próximo passo
Geração e carga dos dados: veja o script em `geracao/gerar_base_sintetica.py`.
