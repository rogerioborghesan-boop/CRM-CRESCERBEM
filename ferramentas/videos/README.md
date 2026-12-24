# Vídeos das telas e teste geral do CRM
CRM de demonstração com banco de mentira (`mock.js`) e clientes fictícios (`seed.js`). Nada vai para o banco de verdade.
1. Copie esta pasta para `/home/claude/demo`, com atalhos para `modelos`, `dados`, `icones` e a voz `tts/pt_BR-faber-medium.onnx` (Piper).
2. `bash monta.sh` cria o `app.html`; `python3 -m http.server 8765` abre a demonstração.
3. `python3 roteiros.py bens` ensaia; `python3 roteiros.py rec bens` grava em `videos/bens.mp4`. Sem nome, faz todos.
4. `python3 crawl.py` abre todas as telas e botões (admin, gestor e colaborador) e lista os erros.
