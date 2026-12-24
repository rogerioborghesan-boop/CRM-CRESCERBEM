"""Vídeos das telas do CRM Crescer Bem (demonstração com dados fictícios)."""
import asyncio,json,time,sys,subprocess,wave,os,hashlib,base64,shutil
from playwright.async_api import async_playwright
TTS='/home/claude/demo/tts'
def fon(t):
    for a,b in [('CRM','cê erre ême'),('CPF','cê pê éfe'),('PDF','pê dê éfe'),('WhatsApp','uótsápi'),('CAF','cáfi'),('CCIR','cê cê i érre'),('ITR','i tê érre'),('CEP','cépi'),('GPS','gê pê ésse'),('KML','cá ême éle'),('MKT','marketing'),('R$','reais'),('Drive','dráive'),('Proagro','pró-agro'),('El Niño','el ninho'),('Epagri','epágri'),('INCRA','íncra'),('pipeline','páipilaine'),('Pipeline','Páipilaine')]: t=t.replace(a,b)
    return t
def voz(t):
    k=hashlib.sha1(t.encode()).hexdigest()[:16];o=f'{TTS}/c/{k}.wav';os.makedirs(TTS+'/c',exist_ok=True)
    if not os.path.exists(o): subprocess.run([sys.executable,'-m','piper','-m',f'{TTS}/pt_BR-faber-medium.onnx','-f',o,'--length-scale','1.05','--sentence-silence','0.25'],input=fon(t).encode(),check=True,capture_output=True)
    w=wave.open(o);return o,w.getnframes()/w.getframerate()
OV=r"""(()=>{if(window.__ov)return;window.__ov=1;const st=document.createElement('style');st.textContent=`
#__cap{position:fixed;left:8px;right:8px;bottom:22px;z-index:2147483646;background:rgba(28,56,38,.94);color:#fff;font:600 17px/1.3 system-ui,Arial;padding:12px 14px;border-radius:14px;box-shadow:0 6px 20px rgba(0,0,0,.35);border-left:6px solid #f28b30;pointer-events:none}
#__cap small{display:block;font-weight:500;font-size:13.5px;opacity:.88;margin-top:3px}#__cap .n{display:inline-block;background:#f28b30;border-radius:999px;padding:1px 9px;margin-right:6px;font-size:14px}
.__tap{position:fixed;z-index:2147483647;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(242,139,48,.35);border:3px solid #f28b30;pointer-events:none;animation:__tp .7s ease-out forwards}@keyframes __tp{0%{transform:scale(.4);opacity:1}100%{transform:scale(1.6);opacity:0}}
#__tit{position:fixed;inset:0;z-index:2147483647;background:linear-gradient(160deg,#2d5238,#4b7d56);color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px;font:700 30px/1.25 system-ui,Arial}
#__tit small{font-weight:500;font-size:18px;margin-top:14px;opacity:.95}#__tit .tag{font-size:14px;font-weight:600;background:#f28b30;padding:4px 12px;border-radius:999px;margin-bottom:18px}#main,#modalBg{scroll-padding-bottom:140px}#main{padding-bottom:150px!important}#modal .acts{position:static!important}.vidL{display:none!important}`;document.head.appendChild(st);
window.__cap=(t,s,n)=>{let c=document.getElementById('__cap');if(!t){c&&c.remove();return}if(!c){c=document.createElement('div');c.id='__cap';document.body.appendChild(c)}c.innerHTML=(n?`<span class="n">${n}</span>`:'')+t+(s?`<small>${s}</small>`:'')};
window.__tap=(x,y)=>{const d=document.createElement('div');d.className='__tap';d.style.left=x+'px';d.style.top=y+'px';document.body.appendChild(d);setTimeout(()=>d.remove(),800)};
window.__tit=(t,s,g)=>{let c=document.getElementById('__tit');if(!t){c&&c.remove();return}if(!c){c=document.createElement('div');c.id='__tit';document.body.appendChild(c)}c.innerHTML=(g?`<div class="tag">${g}</div>`:'')+t+(s?`<small>${s}</small>`:'')};
window.__sc=(e,b)=>{let p=e.parentElement;while(p&&!(['auto','scroll'].includes(getComputedStyle(p).overflowY)&&p.scrollHeight>p.clientHeight+4))p=p.parentElement;if(!p)return 0;const r=e.getBoundingClientRect(),q=p.getBoundingClientRect(),H=innerHeight;const top=b=='start'?q.top+14:Math.max(80,(H-130-Math.min(r.height,420))/2);return __mv(p,r.top-top)};
window.__mv=(p,dy)=>{const ini=p.scrollTop,al=Math.max(0,Math.min(ini+dy,p.scrollHeight-p.clientHeight)),d=al-ini;if(Math.abs(d)<8)return 0;const dur=Math.min(3500,Math.max(600,Math.abs(d)/.45)),t0=performance.now();const f=t=>{const k=Math.min(1,Math.max(0,(t-t0)/dur)),z=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;p.scrollTop=ini+d*z;k<1&&requestAnimationFrame(f)};requestAnimationFrame(f);return dur};
})()"""
ACHA=r"""s=>{const v=e=>e.getClientRects().length>0,n=t=>t.replace(/\s+/g,' ').trim();if(s.startsWith('t=')){const t=s.slice(2);const m=[...document.querySelectorAll('#modal')].filter(v);const roots=m.length?[m[0],document]:[document];for(const R of roots){const L=[...R.querySelectorAll('button,a,label,summary,[onclick],tr,h3,h4,b,.kcard,.card,div,td')].filter(e=>v(e)&&!e.closest('#__cap,#__tit')&&n(e.textContent).includes(t)).sort((a,b)=>a.textContent.length-b.textContent.length);const c=L.find(e=>/^(BUTTON|A|LABEL|SUMMARY)$/.test(e.tagName)&&e.textContent.length<L[0].textContent.length+25);if(L.length)return c||L[0]}return null}return [...document.querySelectorAll(s)].find(v)||document.querySelector(s)}"""
class D:
    def __init__(s,pg,rec): s.pg=pg;s.rec=rec;s.M=[];s.fim=0;s.n=0;s.errs=[];s.nome='';s.sn=0;pg.on('pageerror',lambda e:s.errs.append('ERRO '+str(e)[:200]));pg.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and s.errs.append('CONS '+m.text[:200]));pg.on('dialog',s._d)
    def _d(s,d): asyncio.ensure_future(d.accept(s.resp) if d.type=='prompt' and getattr(s,'resp',None) else d.accept())
    async def w(s,ms): await s.pg.wait_for_timeout(ms if s.rec else min(ms,350))
    async def js(s,c,a=None): return await s.pg.evaluate(c,a)
    async def espera(s):
        r=s.fim-time.time()
        if s.rec and r>0: await s.pg.wait_for_timeout(int(r*1000)+200)
    async def fala(s,txt):
        await s.espera();o,du=voz(txt);s.M.append((o,time.time()));s.fim=time.time()+(du if s.rec else 0)
    async def f(s,txt,leg,sub=None,num=True):
        """fala + legenda"""
        await s.espera();await s.js(OV)
        if not s.rec and s.sn: await s.pg.screenshot(path=f'shots/{s.nome}_{s.sn:02d}.png')
        s.sn+=1
        if num: s.n+=1
        await s.js('([t,x,n])=>__cap(t,x,n)',[leg,sub,s.n if num else None]);await s.fala(txt);await s.w(500)
    async def el(s,q):
        for _ in range(12):
            e=(await s.pg.evaluate_handle(ACHA,q)).as_element()
            if e: return e
            await s.pg.wait_for_timeout(150)
        raise Exception(s.nome+': não achei '+q)
    async def ve(s,q,b='center'):
        e=await s.el(q);ms=await e.evaluate('(e,b)=>__sc(e,b)',b);await s.pg.wait_for_timeout(int(ms or 0)+(300 if s.rec else 60));return e
    async def t(s,q,ms=900,click=True):
        e=await s.ve(q);await e.evaluate("e=>{const p=e.parentElement;if(p&&p.scrollWidth>p.clientWidth+4&&getComputedStyle(p).overflowX!='visible')p.scrollTo({left:e.offsetLeft-p.clientWidth/2+e.offsetWidth/2,behavior:'smooth'})}");await s.w(350)
        bb=await e.bounding_box()
        if bb: await s.js('([x,y])=>__tap(x,y)',[bb['x']+min(bb['width']/2,170),bb['y']+bb['height']/2])
        await s.w(260)
        if click: await e.evaluate("e=>/^(TEXTAREA|SELECT)$/.test(e.tagName)||(e.tagName=='INPUT'&&!/checkbox|radio/.test(e.type))?e.focus():e.click()")
        await s.w(ms) if s.rec else await s.pg.wait_for_timeout(350);return e
    async def d(s,q,txt,ms=350,delay=50):
        e=await s.t(q,150);await e.evaluate("e=>{e.value='';e.focus()}");await s.pg.keyboard.type(str(txt),delay=delay if s.rec else 0)
        await e.evaluate("e=>{e.dispatchEvent(new Event('change',{bubbles:true}));e.blur()}");await s.w(ms)
    async def data(s,q,iso): e=await s.t(q,150);await e.evaluate("(e,v)=>{e.value=v;for(const k of['input','change'])e.dispatchEvent(new Event(k,{bubbles:true}));e.blur()}",iso);await s.w(500)
    async def esc(s,q,rot):
        e=await s.t(q,300);ok=await e.evaluate("(e,l)=>{const o=[...e.options].find(o=>o.text.includes(l));if(!o)return 0;e.value=o.value;e.dispatchEvent(new Event('change',{bubbles:true}));e.blur();return 1}",rot)
        if not ok: raise Exception(f'{s.nome}: opção {rot} em {q}')
        await s.w(700)
    async def cli(s,q,nome,rot):
        e=await s.t(q,150);await e.evaluate("e=>{e.value='';e.focus()}");await s.pg.keyboard.type(nome,delay=70 if s.rec else 0);await s.pg.wait_for_timeout(500)
        v=await s.js("n=>{const c=DB.clientes.find(c=>c.nome.startsWith(n));return `${c.nome} · ${nomeDe('cidades',c.cidade_id)} #${c.id}`}",rot);await e.evaluate("(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.blur()}",v);await s.w(800);await s.pg.wait_for_timeout(250)
    async def rola(s,dy,ms=500):
        d=await s.js("d=>{const m=document.querySelector('#modalBg');return __mv(m.style.display=='flex'?m:document.querySelector('#main'),d)}",dy);await s.pg.wait_for_timeout(int(d or 0));await s.w(ms)
    async def menu(s,rota,ms=1300):
        await s.t('#menuBt',700);await s.t(f'#side a[data-r="{rota}"]',ms);await s.pg.wait_for_timeout(500);await s.js(OV)
    async def vai(s,h): await s.js('h=>{location.hash="#/"+h}',h);await s.pg.wait_for_timeout(900)
    async def aba(s,k,ms=1000): await s.t(f'.tabs [data-t="{k}"]',ms);await s.pg.wait_for_timeout(400)
async def grava(nome,fn,tit,sub,frase,rec,perfil='gestor',ini='painel'):
    async with async_playwright() as p:
        env={**os.environ,'LANGUAGE':'pt_BR','LANG':'pt_BR.UTF-8','LC_ALL':'pt_BR.UTF-8'}
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--lang=pt-BR'],env=env)
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pt-BR',timezone_id='America/Sao_Paulo',geolocation={'latitude':-27.112,'longitude':-49.985},permissions=['geolocation'],ignore_https_errors=True,accept_downloads=True)
        pg=await c.new_page();d=D(pg,rec);d.nome=nome;fr=f'vid_raw/{nome}'
        await pg.goto(f'http://localhost:8765/app.html?p={perfil}#/{ini}');await pg.wait_for_timeout(2300);await d.js(OV);T=[]
        await d.js('([t,x,g])=>__tit(t,x,g)',[tit,sub,'Crescer Bem · CRM · dados de exemplo']);await pg.wait_for_timeout(200)
        if rec:
            os.makedirs(fr,exist_ok=True);cdp=await c.new_cdp_session(pg)
            async def on(ev):
                i=len(T);T.append(ev['metadata']['timestamp']);open(f'{fr}/{i:06d}.jpg','wb').write(base64.b64decode(ev['data']))
                try: await cdp.send('Page.screencastFrameAck',{'sessionId':ev['sessionId']})
                except Exception: pass
            cdp.on('Page.screencastFrame',lambda ev:asyncio.ensure_future(on(ev)))
            await cdp.send('Page.startScreencast',{'format':'jpeg','quality':86,'maxWidth':780,'maxHeight':1688,'everyNthFrame':1})
            for k in range(12):
                await d.js('k=>{document.querySelector("#__tit").style.opacity=k%2?.999:1}',k);await pg.wait_for_timeout(60)
                if len(T)>=2: break
        try:
            await d.fala(frase);await d.espera();await d.js('()=>__tit()');await d.w(300)
            await fn(d);await d.espera();await d.w(500)
            if not rec: await pg.screenshot(path=f'shots/{nome}_{d.sn:02d}.png')
            await d.js('()=>__cap()');await d.fala('Pronto! Ficou com dúvida? Fale com o gestor.');await d.js('([t,x])=>__tit(t,x)',['Pronto!','Dúvidas? Fale com o gestor.']);await d.espera();await d.w(400);await d.js('()=>{document.querySelector("#__tit").style.opacity=.999}');await d.w(200)
        finally:
            if rec:
                await cdp.send('Page.stopScreencast');await asyncio.sleep(.4);t1=time.time()
                with open(f'{fr}/l.txt','w') as F:
                    for i,x in enumerate(T): F.write(f"file '{i:06d}.jpg'\nduration {max(.001,(T[i+1] if i+1<len(T) else t1)-x):.4f}\n")
                    F.write(f"file '{len(T)-1:06d}.jpg'\n")
            e=await d.js('[...new Set(NAOIMPL)].filter(x=>!/operacoes.or/.test(x))')
            if d.errs or e: print(nome,'!!',d.errs[:5],e[:5])
            await b.close()
    if rec:
        import numpy as np
        t0=T[0];sr=22050;n=int((t1-t0+.3)*sr);mix=np.zeros(n,np.float32)
        for o,t in d.M:
            w=wave.open(o);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32);k=int(max(0,t-t0)*sr);a=a[:max(0,n-k)];mix[k:k+len(a)]+=a
        with wave.open(f'{fr}/a.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(mix,-32000,32000).astype(np.int16).tobytes())
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{fr}/l.txt','-an','-vf','fps=20,scale=720:-2,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','2','-x264-params','rc-lookahead=15','-crf','28',f'{fr}/v.mp4'],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{fr}/v.mp4','-i',f'{fr}/a.wav','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5','-c:a','aac','-b:a','64k','-ar','44100','-shortest','-movflags','+faststart',f'videos/{nome}.mp4'],check=True)
        du=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size','-of','csv=p=0',f'videos/{nome}.mp4'],capture_output=True,text=True).stdout.strip();print('OK',nome,du,'quadros',len(T),flush=True)
    else: print('ok ensaio',nome,d.sn,flush=True)
