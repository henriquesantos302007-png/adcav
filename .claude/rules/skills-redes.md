# Skills de YouTube e Instagram (valem para todos os canais)

As skills `yt-*` e `ig-*` em `.claude/skills/` foram copiadas de Jakeschincariol/youtube-agent-skill e instagram-agent-skill (licença MIT). `yt-*` serve aos canais do YouTube e `ig-*` aos perfis do Instagram.

As regras do canal (voz, personagens, capas, idioma) mandam sobre qualquer skill. Elas ficam no `CLAUDE.md` da branch de cada canal: não levar o de um canal para outro.

As skills foram escritas em inglês, para quem fala com a câmera e vende algo. Aqui vale:
- Escrever no idioma do canal. O perfil de voz é o do canal, não `~/.claude/youtube/voice.md` nem `~/.claude/instagram/voice.md`. Não gravar nada em `~/.claude`, que é apagado com o ambiente.
- Capas: se o canal pede capa sem texto, ignorar o texto de capa que `yt-package` sugere.
- `hookscore.py` só entende inglês e dá nota baixa a gancho bom em português. Usar as fórmulas de `hooks.json` como ideia e julgar o gancho sem a nota.
- `caption.py` não reconhece pedidos em português ("salva", "comenta") e corta hashtag com acento. Valem o tamanho, a primeira linha e o limite de 5 hashtags.
- `beats.py`: passar em `--wpm` o ritmo da voz do canal. Funcionam em português: a duração de `beats.py` e os limites de tamanho de `title.py`.
- `retention.py` chama de abertura os primeiros 30 s, que num Short são quase o vídeo todo: ignorar o veredito "HOOK LEAK" e olhar a queda nos primeiros 3 s e os "CLIFFS".
- Post de frase não precisa de número, oferta nem venda. Não inventar autor de frase nem fato.
- `ig-human`, `yt-seo` e outras citadas dentro das skills não foram instaladas: pular essa etapa.
