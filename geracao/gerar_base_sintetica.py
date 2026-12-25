
# gerar_base_sintetica.py - base 100% SINTETICA de banda larga (nenhum dado real de qualquer empresa)
import numpy as np, pandas as pd, os
SEED=20261207; rng=np.random.default_rng(SEED)
N_CLI=20000; N_REQ_ALVO=7000
D0=pd.Timestamp('2023-11-01'); D1=pd.Timestamp('2026-11-30')
OUT='dados'; os.makedirs(OUT,exist_ok=True)

LOC=[('SP','Sao Paulo','Capital',20),('SP','Guarulhos','Metropolitana',4),('SP','Osasco','Metropolitana',3),
('RJ','Rio de Janeiro','Capital',12),('RJ','Niteroi','Metropolitana',2.5),('RJ','Duque de Caxias','Metropolitana',2),
('MG','Belo Horizonte','Capital',6),('MG','Contagem','Metropolitana',2),('MG','Betim','Metropolitana',1.5),
('ES','Vitoria','Capital',1),('ES','Vila Velha','Metropolitana',1.5),('ES','Serra','Metropolitana',1.5),
('PR','Curitiba','Capital',4.5),('PR','Sao Jose dos Pinhais','Metropolitana',1),('PR','Colombo','Metropolitana',0.8),
('SC','Florianopolis','Capital',1.5),('SC','Sao Jose','Metropolitana',0.8),('SC','Palhoca','Metropolitana',0.6),
('RS','Porto Alegre','Capital',3.5),('RS','Canoas','Metropolitana',1),('RS','Gravatai','Metropolitana',0.8),
('MS','Campo Grande','Capital',1.5),('MS','Sidrolandia','Metropolitana',0.2),('MS','Terenos','Metropolitana',0.1),
('MT','Cuiaba','Capital',1.3),('MT','Varzea Grande','Metropolitana',1),('MT','Santo Antonio do Leverger','Metropolitana',0.1),
('GO','Goiania','Capital',3.5),('GO','Aparecida de Goiania','Metropolitana',2),('GO','Senador Canedo','Metropolitana',0.5),
('DF','Brasilia','Capital',4),('DF','Taguatinga','Metropolitana',1),('DF','Ceilandia','Metropolitana',1),
('BA','Salvador','Capital',4),('BA','Lauro de Freitas','Metropolitana',0.8),('BA','Camacari','Metropolitana',0.8),
('SE','Aracaju','Capital',1),('SE','Nossa Senhora do Socorro','Metropolitana',0.5),('SE','Sao Cristovao','Metropolitana',0.3),
('AL','Maceio','Capital',1.5),('AL','Rio Largo','Metropolitana',0.3),('AL','Marechal Deodoro','Metropolitana',0.2),
('PE','Recife','Capital',3),('PE','Jaboatao dos Guararapes','Metropolitana',1.5),('PE','Olinda','Metropolitana',1),
('PB','Joao Pessoa','Capital',1.5),('PB','Cabedelo','Metropolitana',0.3),('PB','Bayeux','Metropolitana',0.3),
('RN','Natal','Capital',1.5),('RN','Parnamirim','Metropolitana',0.7),('RN','Sao Goncalo do Amarante','Metropolitana',0.3),
('CE','Fortaleza','Capital',4),('CE','Caucaia','Metropolitana',1),('CE','Maracanau','Metropolitana',0.9),
('PI','Teresina','Capital',1.3),('PI','Altos','Metropolitana',0.1),('PI','Jose de Freitas','Metropolitana',0.1),
('MA','Sao Luis','Capital',1.8),('MA','Sao Jose de Ribamar','Metropolitana',0.6),('MA','Paco do Lumiar','Metropolitana',0.4),
('PA','Belem','Capital',2.3),('PA','Ananindeua','Metropolitana',1),('PA','Marituba','Metropolitana',0.3),
('AP','Macapa','Capital',0.7),('AP','Santana','Metropolitana',0.3),('AP','Mazagao','Metropolitana',0.05),
('AM','Manaus','Capital',2.5),('AM','Iranduba','Metropolitana',0.1),('AM','Manacapuru','Metropolitana',0.1),
('RR','Boa Vista','Capital',0.6),('RR','Cante','Metropolitana',0.03),('RR','Mucajai','Metropolitana',0.03),
('RO','Porto Velho','Capital',0.8),('RO','Candeias do Jamari','Metropolitana',0.05),('RO','Itapua do Oeste','Metropolitana',0.02),
('AC','Rio Branco','Capital',0.6),('AC','Bujari','Metropolitana',0.03),('AC','Senador Guiomard','Metropolitana',0.05),
('TO','Palmas','Capital',0.5),('TO','Porto Nacional','Metropolitana',0.1),('TO','Paraiso do Tocantins','Metropolitana',0.1)]
loc=pd.DataFrame(LOC,columns=['uf','cidade','tipo_cidade','peso']); loc.insert(0,'id_localidade',range(1,len(loc)+1))
w=loc.peso.values/loc.peso.sum()

cli=pd.DataFrame({'documento':[f'DOC{i:06d}' for i in range(1,N_CLI+1)]})
cli['id_localidade']=rng.choice(loc.id_localidade,N_CLI,p=w)
cli['segmento']=rng.choice(['Residencial','Pequena empresa'],N_CLI,p=[.9,.1])
nsv=rng.choice([1,2,3],N_CLI,p=[.76,.20,.04]); cli['qtd_servicos']=nsv

sv=cli.loc[cli.index.repeat(nsv),['documento']].reset_index(drop=True)
sv.insert(0,'service_id',[f'SVC{i:06d}' for i in range(1,len(sv)+1)])
planos=[('100 Mega',99.9,.25),('300 Mega',119.9,.35),('500 Mega',149.9,.22),('700 Mega',179.9,.12),('1 Giga',249.9,.06)]
pi=rng.choice(len(planos),len(sv),p=[p[2] for p in planos])
sv['plano']=[planos[i][0] for i in pi]; sv['mensalidade']=[planos[i][1] for i in pi]
sv['tecnologia']=rng.choice(['Fibra','Radio'],len(sv),p=[.85,.15])
sv['data_ativacao']=D0-pd.to_timedelta(rng.integers(30,2000,len(sv)),unit='D')
late=rng.random(len(sv))<.18
sv.loc[late,'data_ativacao']=D0+pd.to_timedelta(rng.integers(0,1000,late.sum()),unit='D')
sv['data_cancelamento']=pd.NaT

meses=pd.date_range(D0,D1,freq='D')
dias=np.array(meses); mes=pd.DatetimeIndex(dias).month
sazon=np.where(np.isin(mes,[1,2,12]),1.15,np.where(np.isin(mes,[6,7]),0.9,1.0))
tend=np.linspace(.9,1.15,len(dias)); wd=np.where(pd.DatetimeIndex(dias).dayofweek>=5,.5,1.0)
pdia=sazon*tend*wd; pdia/=pdia.sum()
nreq=int(N_REQ_ALVO/1.03)
datas=np.sort(rng.choice(dias,nreq,p=pdia))

MOT=[('Preco',.26,.50),('Concorrencia',.18,.60),('Mudanca de endereco',.14,.75),('Instabilidade/qualidade',.20,.42),
('Dificuldade financeira',.10,.55),('Atendimento',.07,.40),('Outros',.05,.45)]
CAN={'HUMANO':(['Call Center','Loja','Chat'],[.55,.15,.30]),'AUTOMATICO':(['App','Portal','URA'],[.5,.3,.2]),'RISCO':(['Call Center','Chat','Ouvidoria'],[.5,.3,.2])}
PCH={'HUMANO':.34,'AUTOMATICO':.58,'RISCO':.52}
docs_por_svc=sv.documento.values; svid=sv.service_id.values
ativ=sv.data_ativacao.values.copy(); canc=np.full(len(sv),np.datetime64('NaT'),dtype='datetime64[ns]')
rows=[]; k=0
for d in datas:
    elig=np.where((ativ<d)&(np.isnat(canc)))[0]
    wts=sv.iloc[elig].documento.map(cli.set_index('documento').qtd_servicos).values**1.5
    idxs=[rng.choice(elig,p=wts/wts.sum())]
    if rng.random()<.06:
        mesmo=[j for j in elig if docs_por_svc[j]==docs_por_svc[idxs[0]] and j!=idxs[0]]
        if mesmo: idxs.append(mesmo[0])
    tp=rng.random(); mi=rng.choice(len(MOT),p=[m[1] for m in MOT])
    reg=rng.choice(['HUMANO','AUTOMATICO','RISCO'],p=[.55,.35,.10])
    real=reg
    if reg=='HUMANO' and rng.random()<.08: real='RISCO'
    for j in idxs:
        k+=1
        can=rng.choice(CAN[reg][0],p=CAN[reg][1])
        pc=(PCH[real]+(MOT[mi][2]-.53))
        churn=rng.random()<min(max(pc,.05),.95)
        fech=pd.Timestamp(d)+pd.Timedelta(days=int(rng.choice([0,1,2],p=[.6,.3,.1])))
        if churn: canc[j]=np.datetime64(fech)
        rows.append((f'SOL{k:06d}',docs_por_svc[j] if False else svid[j],pd.Timestamp(d).date(),reg,'S' if real=='RISCO' else 'N',can,MOT[mi][0],'CANCELADO' if churn else 'RETIDO',fech.date()))
    if k>=N_REQ_ALVO: break
req=pd.DataFrame(rows,columns=['id_solicitacao','service_id','data_solicitacao','tipo_registrado','sinalizador_risco','canal','motivo','desfecho','data_fechamento'])
sv['data_cancelamento']=pd.to_datetime(canc)
req=req.merge(sv[['service_id','documento']],on='service_id',how='left')
req=req[['id_solicitacao','documento','service_id','data_solicitacao','tipo_registrado','sinalizador_risco','canal','motivo','desfecho','data_fechamento']]

raw=req.copy()
v=rng.random(len(raw))
raw.loc[v<.03,'motivo']=raw.loc[v<.03,'motivo'].str.upper()
raw.loc[(v>=.03)&(v<.05),'motivo']=raw.loc[(v>=.03)&(v<.05),'motivo']+' '
raw.loc[(v>=.05)&(v<.06),'motivo']=None
dup=raw.sample(frac=.012,random_state=SEED); raw=pd.concat([raw,dup]).sort_values(['data_solicitacao','id_solicitacao']).reset_index(drop=True)
sv['data_ativacao']=sv.data_ativacao.dt.date; sv['data_cancelamento']=sv.data_cancelamento.dt.date
cli.drop(columns='qtd_servicos').to_csv(f'{OUT}/clientes.csv',index=False)
sv.to_csv(f'{OUT}/servicos.csv',index=False); loc.drop(columns='peso').to_csv(f'{OUT}/localidades.csv',index=False)
raw.to_csv(f'{OUT}/solicitacoes_raw.csv',index=False)
print('ok')
