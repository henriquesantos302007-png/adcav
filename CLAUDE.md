# Canal Reino Narrado: voz fixa

Aplica-se a qualquer vídeo, Short ou narração do canal Reino Narrado. O resto deste repositório não usa estas regras.

A voz do canal está em `reino-narrado/voz/voz.json`. É uma voz da biblioteca da ElevenLabs, usada pelo `voice_id`. Não foi clonada, e nunca se diz que foi.

Para cada roteiro novo, sem pedir gravação ao utilizador:

1. Escreve a narração em português do Brasil e guarda-a em `reino-narrado/voz/roteiros/<slug>.txt`.
2. Cria a emoção primeiro com o texto: frases curtas, pontos e reticências. Usa no máximo uma ou duas etiquetas por roteiro (`[softly]`, `[nervous]`, `[curious]`, `[whispers]`), só na frase que precisa. Não uses `[serious]`: num teste baixou o tom de 142 para 110 Hz. Nunca uses etiquetas que mudem a voz: `[deep voice]`, `[high voice]`, `[raspy]`, `[childlike voice]`, `[elderly voice]`, sotaques ou `[singing]`.
3. Vê o saldo com `account_get_usage` e o custo com `estimate_only`. Se não chegar, diz quanto falta e quando renova. Não troques de voz nem de modelo.
4. Gera com `creative_generate_speech`: `voice_id`, `model_id` e `generations_count` = `takes` de `voz.json`. Um roteiro de cada vez, porque o plano grátis recusa pedidos em paralelo.
5. Descarrega o mp3, transcreve-o e compara com o roteiro. Corre `python3 reino-narrado/voz/conferir.py <mp3>`. Se falhar, não montes o vídeo com esse áudio sem avisar. O ritmo de referência é `ritmo_ppm`.
6. Monta o vídeo com esse áudio.

Se a voz deixar de existir na ElevenLabs, avisa o utilizador antes de usar outra. `referencia.mp3` é a gravação original e serve para comparar ou para uma ferramenta que exija áudio de referência.

Capas: chamativas, sem texto e diferentes umas das outras. Muda a cor e a cena em cada vídeo; a lua vermelha não é para repetir em todas.
