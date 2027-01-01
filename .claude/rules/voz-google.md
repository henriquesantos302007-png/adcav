# Gerar voz pelo Google (Gemini TTS), vale para todos os canais

Pedido pelo dono em 01/01/2027. É uma ferramenta a mais: **não troca a voz fixa de nenhum canal**. A voz de cada canal está no `CLAUDE.md` da branch dele. Usar o Google para vozes de personagens, para testes ou quando o dono pedir. Sem créditos na ElevenLabs, avisar e oferecer o Google, nunca trocar em silêncio.

Script: `.claude/voz-google/gerar.py` (só Python, sem instalar nada).
- Vozes prontas do Brasil: `python3 .claude/voz-google/gerar.py vozes`
- Criar voz: `python3 .claude/voz-google/gerar.py criar "Nome" "descrição em inglês: idade, região, timbre, jeito"`. Imprime o id `voice_...` e guarda uma amostra. Anotar o id no `CLAUDE.md` do canal: criar de novo a mesma descrição dá outra voz.
- Gerar: `python3 .claude/voz-google/gerar.py falar falas.json saida.wav`, com `falas.json` = `[{"voz": "voice_...", "texto": "...", "estilo": "scolding but affectionate"}]`. Uma entrada por fala; o script junta tudo com 0,4 s de pausa.

Como escrever:
- `texto` é lido ao pé da letra. Emoção da fala inteira vai em `estilo`, curta e em inglês, ou vazia. Não usar as marcas `[calm]` da ElevenLabs.
- Sons e pausas no meio do texto, em inglês: `<laugh>`, `<chuckle>`, `<sigh>`, `<gasp>`, `<scream>`, `<short pause>`, `<long pause>`. MAIÚSCULAS dão ênfase.
- Idade, sexo e sotaque não vão em `estilo`: são da voz.

Regras:
- O plano grátis faz cerca de 10 gerações por dia em cada modelo. Juntar a narração inteira numa só fala. Acabou a cota do modelo principal, o script passa sozinho para o `flash-lite`.
- A chave fica em Network secrets do ambiente `adcav` (host `generativelanguage.googleapis.com`, header `x-goog-api-key`, sem prefixo). O proxy junta a chave sozinho. Erro 403 = chave não salva: pedir ao dono que a salve no claude.ai pelo navegador. Nunca pedir a chave no chat nem gravá-la em arquivo.
- As vozes criadas ficam no projeto do Google da chave e apagam-se após 1 ano sem uso. Uma chave de outro projeto não as vê.
- Não clonar a voz de pessoa real, nem a de um locutor da ElevenLabs.
- Claude não ouve o áudio: transcrever, comparar com o roteiro e pedir ao dono que ouça antes de fixar uma voz.
