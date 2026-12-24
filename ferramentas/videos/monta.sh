cd /home/claude/demo; python3 - <<'P'
import re
s=open('/home/claude/crm-crescerbem/index.html').read()
s,n=re.subn(r'<script[^>]*supabase-js@2[^>]*></script>','<script>window.PERFIL=new URLSearchParams(location.search).get("p")||"gestor"</script><script src="seed.js"></script><script src="mock.js"></script>',s);assert n==1
s=s.replace("if('serviceWorker' in navigator","if(false&&'serviceWorker' in navigator")
open('app.html','w').write(s)
P
