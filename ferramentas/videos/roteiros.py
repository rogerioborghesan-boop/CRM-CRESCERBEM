import sys,asyncio,datetime
from vd import grava
dd=lambda n:(datetime.date.today()+datetime.timedelta(n)).isoformat()
V={}
def v(nome,tit,sub,frase,**k):
    def w(fn): V[nome]=(fn,tit,sub,frase,k);return fn
    return w

@v('clientes','Clientes','achar um cliente e cadastrar um novo','Clientes. Como achar um cliente e como cadastrar um novo.')
async def _(d):
    await d.f('No menu, toque em Clientes.','Menu ☰ › Clientes');await d.menu('clientes')
    await d.f('Os clientes ficam separados por cidade. Toque na cidade para abrir a lista.','Toque na cidade para abrir');await d.t('t=Taió',900)
    await d.f('Para achar mais rápido, digite o nome, o telefone ou a localidade.','Busca: nome, telefone ou localidade');await d.js("()=>document.querySelector('#main').scrollTo({top:0,behavior:'smooth'})");await d.d('#b','Maria',700,90)
    await d.js("()=>{const b=document.querySelector('#b');b.value='';b.dispatchEvent(new Event('input',{bubbles:true}))}")
    await d.f('Para cadastrar, toque em mais Novo cliente.','Toque em + Novo cliente');await d.t('#novo',1000)
    await d.f('Escreva o nome completo. A sigla da pasta é criada sozinha.','Nome completo','a sigla da pasta sai do nome');await d.d('#f_nome','Paulo Modelo Fischer',600)
    await d.f('Preencha o CPF, o nascimento e o estado civil.','CPF, nascimento e estado civil');await d.d('#f_cpf_cnpj','000.000.055-00',200);await d.data('#f_data_nascimento','1980-05-12');await d.t('#modal [data-v="Casado(a)"]',500)
    await d.f('Informe o telefone, a cidade e a localidade.','Telefone, cidade e localidade');await d.d('#f_telefone','(47) 90000-0155',200);await d.esc('#f_cidade_id','Taió');await d.d('#f_localidade','Ribeirão Exemplo',400)
    await d.f('No fim, escolha o banco do cliente e a cidade da agência.','Banco e cidade da agência');await d.esc('#modal .bb','Sicoob');await d.esc('#modal .bc','Taió')
    await d.f('Toque em Salvar. Só o nome é obrigatório: o resto pode ser completado depois.','Toque em Salvar');await d.t('#modal .acts button[data-i="0"]',1500)
    await d.f('Cliente cadastrado. A ficha dele já está pronta para usar.','Cliente cadastrado!',None,False);await d.w(1200)

@v('dados','Ficha do cliente: Dados','cadastro, família, contatos e banco','Dados do cliente. Cadastro, família, contatos e banco, tudo em uma tela só.',ini='cliente/101')
async def _(d):
    await d.f('Na ficha do cliente, toque na aba Dados.','Ficha do cliente › Dados');await d.aba('dados')
    await d.f('Aqui ficam o nome, o CPF e o nascimento. Corrija direto no campo.','Identificação','corrija direto no campo');await d.ve('#f_cpf_cnpj');await d.w(1000)
    await d.f('Logo abaixo está a família: cônjuge, filhos, pais, e também avalista e sócio.','Família, avalistas e sócios');await d.ve('#famNome');await d.w(1200)
    await d.f('Para incluir alguém, toque em mais Pessoa da família.','+ Pessoa da família');await d.t('t=+ Pessoa da família',700)
    await d.js("()=>{const l=[...document.querySelectorAll('#tab .lfam')].pop();l.id='__nova'}");await d.esc('#__nova .ft','Filho');await d.d('#__nova .fn','Bianca Exemplo da Silva',300)
    await d.f('Se a pessoa já é cliente, use Ligar quem já é cliente. Os dois cadastros ficam na mesma família.','🔗 Ligar quem já é cliente','os cadastros ficam na mesma família');await d.ve('#ligaCad');await d.w(900)
    await d.f('Em Contato e endereço, escolha a cidade e a localidade. O CEP é buscado sozinho.','Contato e endereço');await d.ve('#f_cidade_id');await d.w(900)
    await d.f('Informe o enquadramento e a validade do CAF.','Enquadramento e validade do CAF');await d.ve('#f_caf_validade');await d.w(900)
    await d.f('No banco, coloque a cidade da agência, o gerente e o contato dele. Pode ter mais de um banco.','Banco, agência e gerente');await d.ve('#tab .bb');await d.w(900)
    await d.f('Toque em Salvar alterações.','Salvar alterações');await d.t('#sv',1600)

@v('terras','Ficha do cliente: Terras','imóveis, documentos e contrato','Terras. Os imóveis do cliente, a conferência dos documentos e o contrato.',ini='cliente/101')
async def _(d):
    await d.f('Na ficha do cliente, toque na aba Terras.','Ficha do cliente › Terras');await d.aba('terras')
    await d.f('No alto aparecem a área total, a própria e a arrendada.','Área total, própria e arrendada');await d.w(900)
    await d.f('Verde: o documento está na pasta. Amarelo: tem o número, mas falta o arquivo. Vazio: falta tudo.','✅ tem · 🟡 falta o arquivo · ⬜ falta');await d.ve('t=Demonstrativo do CAR');await d.w(1500)
    await d.f('Toque no documento verde para abrir o arquivo no Drive.','Toque no verde para abrir no Drive');await d.w(900)
    await d.f('Para incluir um imóvel, toque em mais Imóvel.','+ Imóvel');await d.t('#nT',900)
    await d.f('Escolha se é própria, arrendada, comodato ou parceria. Informe a área e a matrícula.','Tipo, área e matrícula');await d.esc('#f_tipo','Arrendada');await d.d('#f_area_ha','7',200);await d.d('#f_proprietario','Rosa Modelo Kuhnen',200);await d.d('#f_matricula','30.003',300)
    await d.f('Salve. O imóvel entra na lista.','Salvar');await d.t('#modal .acts button[data-i="0"]',1300)
    await d.f('Terra arrendada precisa de contrato. Toque em Montar contrato.','📄 Montar contrato');await d.t('[data-ct="2"]',1000)
    await d.f('Escolha o tipo, o banco, a área e o prazo.','Tipo, banco, área e prazo');await d.d('#f_pag','20 sacas de milho por hectare/ano',500,35)
    await d.f('Toque em Montar. O contrato abre com os dados do cadastro, e o que falta fica em amarelo.','Montar','o que falta fica em amarelo');await d.t('#modal .acts button[data-i="0"]',1800)
    await d.f('Complete e toque em Baixar Word preenchido.','Baixar Word preenchido');await d.ve('t=Baixar Word preenchido');await d.w(1200)

@v('areas','Ficha do cliente: Áreas','o mapa das lavouras do cliente','Áreas. O mapa das lavouras do cliente.',ini='cliente/101')
async def _(d):
    await d.f('Na ficha do cliente, toque na aba Áreas.','Ficha do cliente › 🌾 Áreas');await d.aba('areas',1500)
    await d.f('Escolha o ano e a cultura. O mapa mostra só o que você marcou.','Escolha o ano e a cultura');await d.t('[data-an="2026"]',900);await d.t('[data-cu="MILHO"]',900)
    await d.f('Cada lavoura aparece desenhada, com a cor da cultura e os hectares.','A cor é da cultura');await d.ve('#mapa');await d.w(2500)
    await d.f('Para medir um terreno, toque em Desenhar perímetro e marque os cantos no mapa.','✏️ Desenhar perímetro');await d.ve('#tPol');await d.w(1200)
    await d.f('Mais abaixo está a lista das áreas. Marque as que você precisa e baixe o KML.','Lista das áreas › Baixar KML');await d.ve('#bxSel');await d.w(1200)
    await d.f('Vai usar a mesma área em outro projeto? Toque em Usar em projeto.','↪ Usar em projeto');await d.ve('[data-au]');await d.w(1200)

@v('rendas','Ficha do cliente: Rendas','a renda de cada safra com preço de mercado','Rendas. A renda do cliente em cada safra, calculada com o preço de mercado.',ini='cliente/101')
async def _(d):
    await d.f('Na ficha do cliente, toque na aba Rendas.','Ficha do cliente › 💰 Rendas');await d.aba('rendas')
    await d.f('Cada safra tem a sua renda. Toque na safra para trocar.','Cada safra tem a sua renda');await d.t('[data-sf="2024/2025"]',1300);await d.t('[data-sf="2025/2026"]',1000)
    await d.f('Para incluir, toque em mais Renda.','+ Renda');await d.t('#rMais',800);await d.js("()=>{const l=[...document.querySelectorAll('#tab .lrenda')].pop();l.id='__r';l.closest('.lrendaB').querySelector('.rp').id='__rp'}")
    await d.f('Escolha Pecuária e escreva Leite. Coloque o número de vacas.','Tipo, produto e quantidade');await d.esc('#__r .rk','Pecuária');await d.d('#__r .rc','Leite',500);await d.d('#__r .rq','10',400);await d.esc('#__r .rm','Cabeça')
    await d.f('Informe a produtividade. O preço vem do mercado, e a renda é calculada na hora.','Produtividade','o preço vem do mercado');await d.d('#__rp','8000',900)
    await d.f('Se o cliente vende por outro preço, escreva por cima. O preço do mercado continua como referência.','Pode escrever outro preço');await d.w(1200)
    await d.f('Informe quanto a família gasta por ano, para sair a receita líquida, e salve.','Manutenção da família › Salvar');await d.d('#rMan','48000',500);await d.t('#rSalva',1500)
    await d.f('No fim da tela fica o relatório de notas, com o período e o total vendido.','Relatório de notas');await d.ve('#nNova');await d.w(1200)

@v('bens','Ficha do cliente: Bens','máquinas, veículos e benfeitorias','Bens. Máquinas, veículos e benfeitorias do cliente.',ini='cliente/101')
async def _(d):
    await d.f('Na ficha do cliente, toque na aba Bens.','Ficha do cliente › 🚜 Bens');await d.aba('bens')
    await d.f('Aqui estão os bens, com marca, ano, modelo, número de série e valor.','Marca, ano, modelo, série e valor');await d.w(1500)
    await d.f('Para incluir, toque em mais Bem.','+ Bem');await d.t('#nB',900)
    await d.f('Escolha o tipo e preencha a marca, o ano e o modelo.','Tipo, marca, ano e modelo');await d.esc('#f_tipo','Colheitadeira');await d.d('#f_marca','Marca Exemplo',200);await d.d('#f_ano','2019',200);await d.d('#f_modelo','C 100',300)
    await d.f('Coloque o número de série e o valor. O banco pede os dois.','Número de série e valor');await d.d('#f_numero_serie','EX0003',300);await d.d('#f_valor','220.000',500)
    await d.f('Toque em Salvar. O total em bens é atualizado.','Salvar');await d.t('#modal .acts button[data-i="0"]',1800)

@v('operacao','Nova operação','custeio, investimento, laudo e garantias','Nova operação. Custeio, investimento, laudo ou serviço para o cliente.',ini='cliente/103')
async def _(d):
    await d.f('Na ficha do cliente, toque em mais Nova operação.','+ Nova operação');await d.t('#nOp',1000)
    await d.f('Escolha o serviço. Aqui, custeio.','Serviço');await d.esc('#f_servico_id','Custeio')
    await d.f('Escreva o que está sendo financiado.','O que está sendo financiado');await d.d('#f_descricao','milho',400,80)
    await d.f('Escolha a etapa, o banco e a cidade da agência.','Etapa, banco e agência');await d.esc('#f_etapa_id','Pendente documentos');await d.esc('#f_banco_id','Sicoob');await d.esc('#f_agencia_cidade_id','Presidente Getúlio')
    await d.f('O programa sai sozinho, conforme o cadastro do cliente.','Programa automático','conforme o enquadramento e o CAF');await d.w(1200)
    await d.f('Marque as garantias. Pode ser mais de uma: o próprio bem, terreno e avalista.','Garantias: pode ter mais de uma');await d.t('t=O próprio bem',700);await d.cli('#f_gav','Nelson','Nelson Exemplo');await d.js("()=>{const b=document.querySelector('#f_gav').closest('div').querySelector('button')||[...document.querySelectorAll('#modal button')].filter(b=>b.textContent.trim()=='+')[1];b.id='__mais'}");await d.t('#__mais',700)
    await d.f('Toque em Salvar. O código do projeto é criado sozinho.','Salvar','o código é criado sozinho');await d.t('#modal .acts button[data-i="0"]',1800)
    await d.f('A operação aparece na ficha e no pipeline de vendas.','Pronto: está na ficha e no pipeline',None,False);await d.w(1500)

@v('visita','Lançar visita','registrar a visita e já marcar a próxima','Lançar visita. Registre a conversa e já marque o próximo passo.')
async def _(d):
    await d.f('No menu, toque em Lançar visita.','Menu ☰ › Lançar visita');await d.menu('visita')
    await d.f('Escolha o cliente. Se você está na propriedade, ele aparece em Perto de você.','Cliente','ou toque em "Perto de você"');await d.t('#perto button',900)
    await d.f('Diga como foi a visita.','Visita via');await d.t('[data-v="Presencial na propriedade"]',600)
    await d.f('Capture a localização e marque que está na casa do cliente. O endereço vai para o cadastro.','📍 Localização','marque só se estiver na propriedade');await d.t('#gps',900);await d.t('#casa',700)
    await d.f('Escolha o assunto e a temperatura do cliente.','Assunto e temperatura');await d.t('[data-v="Coleta de documentos"]',500);await d.t('[data-v="Quente"]',600)
    await d.f('Ligue a visita à operação que está em andamento.','Operação em andamento');await d.esc('#f_operacao_id','JES.P1')
    await d.f('Escreva o que foi conversado. Ou toque em Transcrever e fale.','O que foi conversado','🎤 Transcrever: você fala, ele escreve');await d.d('#f_descricao','Recebi a matrícula e o CCIR. Falta o relatório de notas.',500,28)
    await d.f('Em Próximo passo, você pode mudar a etapa do funil, sem sair daqui.','Etapa do funil');await d.t('#etPills button:nth-child(4)',900)
    await d.f('Escreva o que falta fazer e o dia. Isso vai sozinho para a agenda.','O que fazer e quando','vai sozinho para a agenda');await d.d('#f_proximo_passo','Buscar relatório de notas',300);await d.data('#f_proxima_data',dd(5))
    await d.f('Se quiser, coloque fotos. Depois, toque em Salvar visita.','Fotos › Salvar visita');await d.t('#sv',1800)
    await d.f('Visita salva. Ela já aparece em Visitas realizadas.','Visita salva!',None,False);await d.w(1200)

@v('visitas','Visitas realizadas','tudo o que foi conversado no campo','Visitas realizadas. Tudo o que foi conversado com os clientes.')
async def _(d):
    await d.f('No menu, toque em Visitas realizadas.','Menu ☰ › Visitas realizadas');await d.menu('visitas')
    await d.f('Escolha o período, e quem fez a visita.','Período e pessoa');await d.data('#di',dd(-20));await d.esc('#fr','Ana')
    await d.f('Cada visita mostra o dia, o assunto, a temperatura e o que foi conversado.','Dia, assunto, temperatura e conversa');await d.rola(260);await d.w(1000)
    await d.f('Em verde, aparece o próximo passo combinado.','Próximo passo combinado');await d.w(1000)
    await d.f('Toque no nome para abrir a ficha do cliente.','Toque no nome para abrir a ficha');await d.t('#lv .cli a',1600)

@v('agenda','Agenda de visitas','marcar, reagendar e dar como feita','Agenda de visitas. Marcar, reagendar e registrar o que foi feito.')
async def _(d):
    await d.f('No menu, toque em Agenda de visitas.','Menu ☰ › Agenda de visitas');await d.menu('agenda')
    await d.f('Você pode ver por dia, semana ou mês.','Dia, semana ou mês');await d.t('[data-ver="sem"]',1100);await d.t('[data-ver="mes"]',800)
    await d.f('Embaixo aparecem as atrasadas, em vermelho, e os próximos agendamentos.','Atrasadas e próximas');await d.ve('t=Atrasadas');await d.w(1100)
    await d.f('Não deu para ir? Toque em Reagendar.','📅 Reagendar');await d.ve('[data-rg]');await d.w(1100)
    await d.f('Já foi? Toque em Lançar visita. A agenda fica como feita.','✅ Lançar visita');await d.ve('[data-lv]');await d.w(1100)
    await d.f('Para marcar, toque em mais Nova agenda.','+ Nova agenda');await d.t('#agNv',1000)
    await d.f('Escolha o cliente, e o próximo passo.','Cliente e próximo passo');await d.cli('#agForm input[data-cli]','Teresa','Teresa');await d.t('t=Assinatura',700)
    await d.f('Coloque o dia e a hora, e salve.','Dia e hora › Salvar');await d.data('#agForm input[type=date]',dd(4));await d.data('#agForm input[type=time]','09:30');await d.js("()=>{const b=[...document.querySelectorAll('#agForm button')].find(b=>/Salvar/.test(b.textContent));b.id='__sv'}");await d.t('#__sv',1700)
    await d.f('Pronto. A visita está na agenda.','Visita marcada!',None,False);await d.w(1000)

@v('pipeline','Pipeline de vendas','cada operação na sua etapa','Pipeline de vendas. Onde está cada operação.')
async def _(d):
    await d.f('No menu, toque em Pipeline de vendas.','Menu ☰ › Pipeline de vendas');await d.menu('pipeline')
    await d.f('No alto, escolha o funil: crédito rural, Proagro, laudos, consórcio ou serviços.','Escolha o funil');await d.w(1000)
    await d.f('Filtre pelo responsável ou pelo banco.','Filtre por responsável e banco');await d.esc('#fb','Sicoob');await d.w(500);await d.esc('#fb','Todos')
    await d.f('Cada coluna é uma etapa. Arraste para o lado para ver as outras.','Cada coluna é uma etapa','arraste para o lado')
    await d.js("()=>{const k=[...document.querySelectorAll('#main *')].find(e=>e.scrollWidth>e.clientWidth+200&&['auto','scroll'].includes(getComputedStyle(e).overflowX)&&!e.classList.contains('tabs'));k.id='__kb';k.scrollIntoView({block:'nearest'});const t0=performance.now();const f=t=>{const p=Math.min(1,Math.max(0,(t-t0)/2600));k.scrollLeft=p*560;p<1&&requestAnimationFrame(f)};requestAnimationFrame(f)}");await d.pg.wait_for_timeout(2800)
    await d.f('Em vermelho aparecem os dias parados na etapa, e a pendência.','Dias parados e pendência');await d.w(1100)
    await d.f('Toque no cartão para abrir a operação, e mude a etapa.','Toque no cartão e mude a etapa');await d.t('t=JES.P1.10.2026',1200);await d.esc('#f_etapa_id','Pronto para lançar')
    await d.f('Salve. O cartão vai para a coluna nova.','Salvar');await d.t('#modal .acts button[data-i="0"]',1700)

@v('painel','Painel de vendas','os números do período e os avisos','Painel de vendas. Os números do período e o que precisa de atenção.')
async def _(d):
    await d.f('O painel é a primeira tela do CRM. No alto ficam os avisos.','Avisos no alto da tela');await d.w(1200)
    await d.f('Toque em ver para abrir as operações paradas, ou os compromissos atrasados.','Toque em "ver" para abrir');await d.w(1000)
    await d.f('Escolha o período. Pode ser hoje, o mês, o ano, ou as datas que você quiser.','Escolha o período');await d.t('[data-p="ano"]',1300)
    await d.f('Aqui estão as visitas, os clientes novos, e as operações abertas.','Indicadores do período');await d.ve('#ind');await d.w(1300)
    await d.f('Mais abaixo, as visitas por dia, e o funil de crédito rural.','Visitas por dia e funil');await d.ve('#fun');await d.w(1500)
    await d.f('Toque em uma etapa do funil, para abrir o pipeline.','Toque na etapa para abrir');await d.w(1200)

@v('coleta','Coleta de dados','a ficha para montar a proposta','Coleta de dados. A ficha de campo para montar a proposta.')
async def _(d):
    await d.f('No menu, toque em Coleta de dados.','Menu ☰ › Coleta de dados');await d.menu('coleta')
    await d.f('Toque em mais Nova coleta de dados.','+ Nova coleta de dados');await d.t('t=+ Nova coleta',1100)
    await d.f('Escolha o cliente e o tipo.','Cliente e tipo');await d.cli('#f_cliente_id','Sérgio','Sérgio');await d.t('[data-v="Custeio"]',500)
    await d.f('Preencha a proposta: finalidade, valor e banco.','1. Proposta');await d.d('#f_finalidade','Custeio de milho',300);await d.d('#f_valor_total','85.000',300);await d.d('#f_banco_linha','Cresol - Pronaf Custeio',400)
    await d.f('Depois, o uso da terra.','2. Uso da terra');await d.d('#f_ha_agricola','15',200);await d.d('#f_ha_pastagem','4',400)
    await d.f('Preencha as tabelas de imóveis, produção, máquinas e avalistas. Em mais linha, você acrescenta outra.','Tabelas: use "+ linha"');await d.ve('[data-rep="agricola"]');await d.d('[data-rep="agricola"] td:nth-child(1) input','Milho',200);await d.d('[data-rep="agricola"] td:nth-child(2) input','15',400)
    await d.f('Escreva o diagnóstico e toque em Salvar coleta. Também dá para imprimir.','Diagnóstico › Salvar coleta');await d.d('#diag','Lavoura bem conduzida. Precisa de armazenagem.',400,28);await d.t('#sv',1600)

@v('modelos','Documentos modelo','contratos e declarações já preenchidos','Documentos modelo. Contratos, declarações e autorizações já preenchidos com os dados do cliente.')
async def _(d):
    await d.f('No menu, toque em Documentos modelo.','Menu ☰ › Documentos modelo');await d.menu('modelos')
    await d.f('Procure pelo nome do documento.','Busque pelo nome');await d.d('#mb','comodato',800,90)
    await d.f('Toque em Preencher.','Preencher');await d.t('#ml [data-pre]',900)
    await d.f('Escolha o cliente, e toque em Continuar.','Escolha o cliente › Continuar');await d.cli('#f_cli','João','João Exemplo');await d.t('#modal .acts button[data-i="0"]',1800)
    await d.f('Os dados do cliente já vêm preenchidos. O que falta aparece em amarelo.','Dados do cliente já preenchidos','o que falta fica em amarelo');await d.rola(420);await d.w(900)
    await d.f('Complete, e toque em Baixar Word preenchido.','Baixar Word preenchido');await d.ve('t=Baixar Word preenchido');await d.w(1200)
    await d.f('Quer o modelo vazio, para preencher à mão? Use o botão Em branco.','Botão "Em branco"',"para preencher à mão");await d.t('#modal [data-x]',900);await d.ve('#ml [data-bra]');await d.w(900)

@v('precos','Tabela de preço','quanto cobrar por serviço','Tabela de preço. Quanto a Crescer Bem cobra por cada serviço.')
async def _(d):
    await d.f('No menu, toque em Tabela de preço.','Menu ☰ › Tabela de preço');await d.menu('precos')
    await d.f('A lista mostra o serviço, a descrição e o valor.','Serviço, descrição e valor');await d.rola(300);await d.w(900)
    await d.f('Procure pelo serviço que você precisa.','Busque o serviço');await d.d('#busca','laudo',900,90)
    await d.f('Para incluir um preço, toque em mais Preço.','+ Preço');await d.t('#novo',1000)
    await d.f('Escolha o serviço, e se a cobrança é valor fixo, porcentagem ou por hectare.','Serviço e forma de cobrança');await d.esc('#f_servico_id','Análise de solo');await d.d('#f_descricao','Análise de solo (exemplo)',200);await d.t('#modal [data-v="fixo"]',400);await d.d('#f_valor','100',400)
    await d.f('Salve, e o preço entra na tabela.','Salvar');await d.t('#modal .acts button[data-i="0"]',1500)

@v('mapa','Mapa de atuação','clientes e lavouras no mapa','Mapa de atuação. Onde estão os clientes e as lavouras.')
async def _(d):
    await d.f('No menu, toque em Mapa de atuação.','Menu ☰ › Mapa de atuação');await d.menu('mapa',2200)
    await d.f('Marque um ano, ou vários. Faça o mesmo com as culturas.','Marque anos e culturas','pode marcar mais de um');await d.t('[data-an="2026"]',900);await d.t('[data-cu="MILHO"]',800);await d.t('[data-cu="SOJA"]',800)
    await d.f('O total de clientes e de hectares muda na hora.','Total de clientes e hectares');await d.ve('#totA');await d.w(1200)
    await d.f('De longe, cada ponto é um cliente. Aproxime para ver o desenho da lavoura.','Cada ponto é um cliente');await d.ve('#mapa');await d.w(3000)
    await d.f('Você também pode filtrar por cliente, banco ou responsável.','Filtre por cliente, banco ou responsável');await d.d('#fBus','Rosa',900,90);await d.ve('#mapa');await d.w(1500)
    await d.f('Nas camadas, dá para ligar o CAR e as áreas do INCRA. Eles aparecem com o mapa bem aproximado.','Camadas: CAR e INCRA');await d.ve('[data-l="car"]');await d.w(1500)

@v('mercado','Mercado e clima','previsão, preços, taxas e notícias','Mercado e clima. Previsão do tempo, preços, taxas do crédito e notícias.')
async def _(d):
    await d.f('No menu, toque em Mercado e Clima.','Menu ☰ › Mercado & Clima');await d.menu('mercado',2200)
    await d.f('Escolha a cidade. Cada dia mostra se está bom, regular ou ruim para o trabalho de campo.','Escolha a cidade','bom, regular ou ruim para o campo');await d.rola(200);await d.w(1500)
    await d.f('Em Preços, acompanhe os produtos pela Epagri.','Preços');await d.t('a[href="#/mercado/precos"]',2000);await d.rola(420);await d.w(1200)
    await d.f('Em Taxas, consulte os juros, os limites e os prazos do crédito rural.','Taxas do crédito rural');await d.js("()=>document.querySelector('#main').scrollTo(0,0)");await d.t('a[href="#/mercado/taxas"]',1600);await d.d('#busca','pronaf',900,90)
    await d.f('E em Notícias, escolha o assunto que você quer ler.','Notícias por assunto');await d.t('a[href="#/mercado/noticias"]',1800);await d.w(900)

@v('frota','Frota','veículos e vistoria do mês','Frota. Os veículos da equipe e a vistoria do mês.')
async def _(d):
    await d.f('No menu, toque em Frota.','Menu ☰ › Frota');await d.menu('frota')
    await d.f('Veja com quem está cada carro, a quilometragem, e se a vistoria do mês foi feita.','Quem está, KM e vistoria do mês');await d.ve('#tb');await d.w(1500)
    await d.f('Para fazer a vistoria, toque em mais Nova vistoria.','+ Nova vistoria');await d.t('#nvi',1800);await d.pg.wait_for_timeout(700)
    await d.f('Escolha o veículo e informe a quilometragem.','Veículo e KM atual');await d.esc('#f_veiculo_id','EXE-1A02');await d.d('#f_km','69950',400)
    await d.f('Marque se está tudo certo, ou escreva o problema.','Tudo OK ou problema');await d.ve('#f_tudo_ok');await d.d('#f_observacao','Pneu dianteiro precisa de troca.',400,30)
    await d.f('Tire as fotos do painel, da frente, da traseira e das laterais.','Fotos do veículo');await d.ve('#ff');await d.w(900)
    await d.f('Salve. O gestor confere e aprova.','Salvar › o gestor aprova');await d.t('#modal .acts button[data-i="0"]',1700)

@v('simuladores','Simuladores de consórcio','parcela, lance e comparação','Simuladores. Parcela, lance, e comparação do consórcio com o financiamento.')
async def _(d):
    await d.f('No menu, abra o Simulador 1, Parcela e lance.','Menu ☰ › Simulador 1');await d.menu('simparcela')
    await d.f('Digite o valor da carta, as taxas e o prazo. A parcela sai na hora.','Carta, taxas e prazo');await d.d('#sim_carta','150.000',300);await d.d('#sim_prazo','120',900)
    await d.f('Coloque o lance em reais ou em porcentagem, e veja como fica depois da contemplação.','Lance em R$ ou em %');await d.d('#sim_lanceValor','50.000',900);await d.rola(300);await d.w(900)
    await d.f('Agora abra Consórcio x financiamento.','Consórcio x financiamento');await d.js("()=>document.querySelector('#main').scrollTo(0,0)");await d.t('.tabs a[href="#/simulador"]',1300)
    await d.f('Informe o crédito, o lance e a taxa do financiamento.','Crédito, lance e taxa');await d.d('#f_credito','150.000',300);await d.d('#f_lp','50.000',300);await d.d('#f_taxa','8',600)
    await d.f('Os dois aparecem lado a lado. Tudo é recalculado quando você muda um número.','Lado a lado');await d.js("()=>{const t=[...document.querySelectorAll('#main table')].pop();if(t)t.id='__cmp'}");await d.ve('#__cmp');await d.w(1800)
    await d.f('No botão Imprimir, você gera a folha para o cliente.','🖨 Imprimir para o cliente');await d.ve('t=Imprimir para o cliente');await d.w(1000)

@v('consorcios','Consórcios','cotas vendidas e acompanhamento','Consórcios. As cotas vendidas e o acompanhamento.')
async def _(d):
    await d.f('No menu, toque em Consórcios.','Menu ☰ › Consórcios');await d.menu('consorcios')
    await d.f('Aqui ficam as cotas vendidas, com o crédito, a parcela e a situação.','Cotas vendidas');await d.w(1200)
    await d.f('Para registrar uma venda, toque em mais Cota.','+ Cota');await d.t('#novo',1000)
    await d.f('Escolha o cliente, e informe o grupo e a cota.','Cliente, grupo e cota');await d.cli('#modal input[data-cli]','Osmar','Osmar');await d.d('#f_grupo','1002',200);await d.d('#f_cota','118',300)
    await d.f('Preencha o crédito, a parcela e o prazo. Depois, salve.','Crédito, parcela e prazo › Salvar');await d.d('#f_credito','200.000',200);await d.d('#f_parcela','2.100',200);await d.d('#f_prazo','120',300);await d.t('#modal .acts button[data-i="0"]',1500)
    await d.f('Quando o cliente for contemplado, abra a cota e mude a situação.','Contemplou? Mude a situação');await d.w(1200)

@v('assinaturas','Painel de assinaturas','mandar os projetos para assinar','Painel de assinaturas. Suba os projetos, marque onde assina e mande aprovar.')
async def _(d):
    await d.f('No menu, toque em Painel de assinaturas.','Menu ☰ › Painel de assinaturas');await d.menu('assinaturas')
    await d.f('Para mandar projetos novos, toque em mais Novo lote.','+ Novo lote');await d.t('#nL',1000)
    await d.f('Marque quem vai assinar. Pode ser mais de uma pessoa.','Quem assina','pode marcar mais de um');await d.w(1300);await d.t('#modal .acts button[data-i="0"]',1300)
    await d.f('Suba os arquivos em PDF, e marque em cada um o lugar da assinatura. Depois, envie para aprovação.','Suba os PDFs e marque o lugar');await d.w(1800)
    await d.f('Quem assina encontra o lote em Para você assinar.','Para quem assina');await d.vai('assinaturas');await d.t('t=Projetos da semana',1300)
    await d.f('Confira os documentos, e toque em Aprovar e assinar.','Conferir › Aprovar e assinar');await d.ve('#apr');await d.w(1300)
    await d.f('Tem algo errado? Toque em Recusar, e escreva o motivo.','Recusar volta para corrigir');await d.ve('#rec');await d.w(1100)
    await d.f('O histórico fica em Projetos assinados.','Histórico: Projetos assinados');await d.menu('assinados',1500);await d.w(700)

@v('marketing','Marketing','leads, agenda, demandas e tráfego','Marketing. Os contatos novos, a agenda, as demandas e os anúncios.')
async def _(d):
    await d.f('No menu, toque em Pipeline pré-venda. Aqui entram os contatos que vieram do marketing.','Menu ☰ › Pipeline pré-venda');await d.menu('prevenda')
    await d.f('Toque em mais Novo lead, e preencha o nome, o telefone e o interesse.','+ Novo lead');await d.t('#nv',900);await d.d('#f_nome','Lead Exemplo Cinco',200);await d.d('#f_telefone','(47) 90000-0319',200);await d.esc('#f_interesse','Custeio');await d.t('#modal .acts button[data-i="0"]',1300)
    await d.f('Quando ele chega em Passado ao campo, o cliente é criado sozinho.','"Passado ao campo" cria o cliente');await d.w(1200)
    await d.f('Em Demandas de MKT, a equipe pede artes e vídeos, com prazo e responsável.','Demandas de MKT');await d.menu('demandas',1500);await d.w(700)
    await d.f('Em Tráfego pago, lance o investido e os contatos gerados. O custo por contato é calculado.','Tráfego pago');await d.menu('trafego',1500);await d.w(1000)
    await d.f('E a Agenda do MKT guarda os compromissos e as publicações.','Agenda do MKT');await d.menu('agendamkt',1500);await d.w(800)

@v('metas','Metas e resultados','meta de cada pessoa e o que já foi feito','Metas e resultados. A meta de cada um e o que já foi feito.')
async def _(d):
    await d.f('No menu, toque em Metas e resultados.','Menu ☰ › Metas e resultados');await d.menu('metas')
    await d.f('Escolha o mês.','Escolha o mês');await d.w(900)
    await d.f('A primeira linha é da empresa. Depois vem cada pessoa, com o feito, a meta e a porcentagem.','Feito, meta e porcentagem');await d.ve('#mt');await d.w(1500)
    await d.f('O gestor toca no número para definir a meta.','O gestor toca para definir a meta');d.resp='15';await d.t('#mt tr:nth-child(3) td[data-k="visitas"]',1600)
    await d.f('O resultado é contado sozinho, pelas visitas e pelas operações lançadas no CRM.','O resultado é contado sozinho');await d.w(1300)

@v('config','Usuários e cadastros','quem acessa e as listas do CRM','Configurações. Quem acessa o CRM, e as listas que ele usa.',perfil='admin')
async def _(d):
    await d.f('No menu, toque em Usuários e cadastros. Só o gestor e o administrador têm acesso.','Menu ☰ › Usuários e cadastros');await d.menu('config')
    await d.f('O administrador cria a pessoa, com e-mail, senha e perfil.','Usuários: e-mail, senha e perfil');await d.w(1300)
    await d.f('Em Funis e etapas, ficam as etapas do pipeline.','Funis e etapas');await d.t('a[href="#/config/funis"]',1500)
    await d.f('Em Serviços, a lista de serviços e a sigla de cada um.','Serviços');await d.t('a[href="#/config/servicos"]',1500)
    await d.f('Em Culturas, a lista de culturas, com a cor que aparece no mapa.','Culturas');await d.t('a[href="#/config/culturas"]',1500)
    await d.f('Na Saúde do CRM, veja os cadastros incompletos e se os robôs estão funcionando.','Saúde do CRM');await d.menu('saude',1800);await d.rola(350);await d.w(900)

async def main():
    rec='rec' in sys.argv;q=[a for a in sys.argv[1:] if a in V] or list(V);ruins=[]
    for n in q:
        fn,t,s,fr,k=V[n]
        try: await grava(n,fn,t,s,fr,rec,**k)
        except Exception as e: ruins.append(n);print('FALHOU',n,str(e)[:300],flush=True)
    print('ruins',ruins)
if __name__=='__main__': asyncio.run(main())
