# Canal "Quem Mandou, Tonho?"

Shorts verticais em português do Brasil: o Tonho (boneco de pano) testa uma ideia ruim, o caramelo acompanha e a vó dá a bronca no fim.

## Voz oficial da narração (usar sempre)
Confirmada pelo dono do canal em 28/12/2026. Vale para todos os vídeos, inclusive os do canal de mistérios.

- Voz: **Will - Deep, Smooth and Affectionate**, biblioteca da ElevenLabs.
- `voice_id`: `CstacWqMhJQlnfLPxRG4`. Modelo: `eleven_v4`.
- Referência: `voz/referencia.mp3` (33,6 s). Nunca pedir outra gravação.
- Ritmo da referência: cerca de 13 caracteres por segundo (152 palavras por minuto), pausas de 0,4 a 0,7 s entre frases. Usar para estimar a duração.

Todo vídeo novo tem narração gerada assim, sem perguntar:
1. Ver os créditos com `account_get_usage`. Se não cobrirem o roteiro, entregar o texto para o dono gerar no site com esta voz, e dizer quantos faltam.
2. Chamar `creative_generate_speech` com o `voice_id` e o modelo acima e `generations_count: 1`. Roteiro inteiro em um áudio, sem música. Só dividir em blocos de até 1.500 caracteres se a ElevenLabs recusar o texto.
3. Adaptar a emoção só com marcações em inglês no texto, uma por mudança de clima: `[calm]`, `[serious]`, `[suspenseful]`, `[somber]`, `[excited]`. Não trocar voz nem modelo.
4. Se a fila gratuita estiver cheia, tentar de novo em outro turno, nunca duas vezes no mesmo.
5. Transcrever o áudio e comparar com o roteiro antes de montar o vídeo.

Isto não é clonagem: é a própria voz da biblioteca. Não clonar a referência em outra ferramenta, porque a voz é de um locutor real. Se ela sair da biblioteca, avisar o dono em vez de trocar por uma parecida.

## Skills de YouTube e Instagram
Em `.claude/skills/`, copiadas de Jakeschincariol/youtube-agent-skill e instagram-agent-skill (licença MIT). Contas: YouTube `@quemmandou_tonho` (Shorts do Tonho) e Instagram `@citando._frases_` (frases e carrosséis).

As skills foram escritas em inglês, para quem fala com a câmera e vende algo. Aqui vale:
- Escrever tudo em português do Brasil. O perfil de voz é este arquivo, não `~/.claude/youtube/voice.md` nem `~/.claude/instagram/voice.md`. Não gravar nada em `~/.claude`, que é apagado com o ambiente.
- `hookscore.py` só entende inglês e dá nota baixa a gancho bom em português. Usar as fórmulas de `hooks.json` como ideia e julgar o gancho sem a nota.
- `caption.py` não reconhece pedidos em português ("salva", "comenta") e corta hashtag com acento. Valem o tamanho, a primeira linha e o limite de 5 hashtags.
- `beats.py`: usar `--wpm 152`, o ritmo da voz oficial. Funcionam em português: a duração de `beats.py` e os limites de tamanho de `title.py`.
- `retention.py` chama de abertura os primeiros 30 s, que num Short são quase o vídeo todo: ignorar o veredito "HOOK LEAK" e olhar a queda nos primeiros 3 s e os "CLIFFS".
- Post de frase não precisa de número, oferta nem venda. Não inventar autor de frase.
- `ig-human`, `yt-seo` e outras citadas dentro das skills não foram instaladas: pular essa etapa.
