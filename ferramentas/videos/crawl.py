import asyncio,re,sys
from playwright.async_api import async_playwright
R='painel clientes modelos precos mapa frota frota/vistorias cidades mercado mercado/precos mercado/clima mercado/taxas mercado/safra mercado/producao mercado/noticias equipe visita visita/101 visitas coleta coleta/novo coleta/novo-101 coleta/601 novaagenda agenda pipeline pipeline/laudos pipeline/proagro pipeline/consorcio pipeline/servicos materiais consorcios consorcios/planos consorcios/adm simparcela simcotas simtodas simulador trafego prevenda agendamkt demandas metas assinaturas assinaturas/1 assinaturas/certificado assinaturas/acessos assinados config/usuarios config/funis config/servicos config/bancos config/culturas config/empresa saude sync perm cliente/101 cliente/102 cliente/104'.split()
BAD=re.compile(r'.{0,40}(undefined|NaN|\[object|\bnull\b|Invalid Date|Erro ao abrir|Infinity).{0,60}')
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for perfil,vw in (('admin',1200),('gestor',390),('colaborador',390)):
   c=await b.new_context(viewport={'width':vw,'height':844},locale='pt-BR',timezone_id='America/Sao_Paulo',geolocation={'latitude':-27.112,'longitude':-49.985},permissions=['geolocation'],ignore_https_errors=True,is_mobile=vw<500,has_touch=vw<500)
   g=await c.new_page();ctx=['ini']
   g.on('pageerror',lambda e:print('  ERRO',ctx[0],str(e)[:200]))
   g.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and print('  CONS',ctx[0],m.text[:220]))
   g.on('dialog',lambda d:asyncio.ensure_future(d.dismiss()))
   async def ver(sel,q):
    t=await g.evaluate('s=>document.querySelector(s)?.innerText||""',sel)
    for m in list(BAD.finditer(t))[:2]: print('  TEXTO',q,'|',m.group(0).strip())
    if sel=='#main' and len(t.strip())<15: print('  VAZIA',q)
    lx=await g.evaluate('document.documentElement.scrollWidth-innerWidth')
    if lx>4: print('  LARGO',q,lx)
   print('=====',perfil,vw)
   await g.goto(f'http://localhost:8765/app.html?p={perfil}#/painel');await g.wait_for_timeout(2500)
   async def cliques(sel,q,maxn=16):
    n=await g.evaluate('s=>document.querySelectorAll(s).length',sel)
    for i in range(min(n,maxn)):
     r=await g.evaluate('''([s,i])=>{const b=document.querySelectorAll(s)[i];if(!b||!b.getClientRects().length)return null;const t=b.textContent.trim();if(/Exclu|Tirar|✕|×|KML|Imprim|PDF|Sair|Baixar|Gerar/.test(t))return null;b.click();return t}''',[sel,i])
     if r is None: continue
     ctx[0]=q+' › '+r[:30]; await g.wait_for_timeout(170)
     if await g.is_visible('#modalBg'):
      await ver('#modal',ctx[0]); await g.evaluate("document.querySelector('#modal [data-x]')?.click()")
     if (await g.evaluate('location.hash'))[2:]!=q.split(' ')[0]:
      await g.evaluate('h=>location.hash="#/"+h',q.split(' ')[0]); await g.wait_for_timeout(350)
      if ' ' in q: await g.evaluate('t=>document.querySelector(`.tabs [data-t="${t}"]`)?.click()',q.split(' ')[1]);await g.wait_for_timeout(250)
   for h in R:
    ctx[0]=h;await g.evaluate('h=>location.hash="#/"+h',h);await g.wait_for_timeout(650);await ver('#main',h)
    if not h.startswith('cliente/'): await cliques('#main button',h)
   for h in ('cliente/101','cliente/102'):
    await g.evaluate('h=>location.hash="#/"+h',h);await g.wait_for_timeout(500)
    for a in await g.evaluate('[...document.querySelectorAll(".tabs [data-t]")].map(x=>x.dataset.t)'):
     ctx[0]=h+' '+a;await g.evaluate('t=>document.querySelector(`.tabs [data-t="${t}"]`)?.click()',a);await g.wait_for_timeout(500);await ver('#main',ctx[0]);await cliques('#tab button',h+' '+a)
    for s in ('#nOp','#nDoc','#nEd'):
     await g.evaluate('h=>location.hash="#/"+h',h);await g.wait_for_timeout(250);ctx[0]=h+s;await g.evaluate('s=>document.querySelector(s)?.click()',s);await g.wait_for_timeout(400);await ver('#modal',ctx[0]);await g.evaluate("document.querySelector('#modal [data-x]')?.click()")
   print('  naoimpl',await g.evaluate('[...new Set(NAOIMPL)].slice(0,20)'))
   await c.close()
  await b.close()
asyncio.run(main())
