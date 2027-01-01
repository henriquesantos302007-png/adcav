# Canal "Quem Mandou, Tonho?"

Shorts verticais em português do Brasil: o Tonho (boneco de pano) testa uma ideia ruim, o caramelo acompanha e a vó dá a bronca no fim.

## Vídeos novos
Quando o dono mandar um tema, usar a skill `yt-video`, sem fazer perguntas.

Estilos: 2D (padrão), 3D e realista. Textos e títulos sem nada genérico nem jeito de IA: `.claude/skills/yt-video/texto.md` (pedido do dono em 01/01/2027).

## Voz da narração: Google
Mudança pedida pelo dono em 01/01/2027: a narração dos vídeos é feita pelo Google. A ElevenLabs só entra quando ele pedir.

- Voz: `pt-br-storyteller-2` (homem, grave, comediante). Escolhida por Claude, **à espera de o dono ouvir e aprovar**. Se ele aprovar, apagar esta frase.
- `estilo` habitual: `playful, mischievous storyteller`. Como gerar: `.claude/rules/voz-google.md`.

## Voz da ElevenLabs (só quando o dono pedir)
Confirmada pelo dono em 28/12/2026 e usada até 01/01/2027.

- Voz: **Will - Deep, Smooth and Affectionate**, biblioteca da ElevenLabs.
- `voice_id`: `CstacWqMhJQlnfLPxRG4`. Modelo: `eleven_v4`.
- Referência: `voz/referencia.mp3` (33,6 s). Nunca pedir outra gravação.
- Ritmo da referência: cerca de 13 caracteres por segundo (152 palavras por minuto), pausas de 0,4 a 0,7 s entre frases. Usar para estimar a duração.

Quando ele pedir a ElevenLabs, gerar assim:
1. Ver os créditos com `account_get_usage`. Se não cobrirem o roteiro, entregar o texto para o dono gerar no site com esta voz, e dizer quantos faltam.
2. Chamar `creative_generate_speech` com o `voice_id` e o modelo acima e `generations_count: 1`. Roteiro inteiro em um áudio, sem música. Só dividir em blocos de até 1.500 caracteres se a ElevenLabs recusar o texto.
3. Adaptar a emoção só com marcações em inglês no texto, uma por mudança de clima: `[calm]`, `[serious]`, `[suspenseful]`, `[somber]`, `[excited]`. Não trocar voz nem modelo.
4. Se a fila gratuita estiver cheia, tentar de novo em outro turno, nunca duas vezes no mesmo.
5. Transcrever o áudio e comparar com o roteiro antes de montar o vídeo.

Isto não é clonagem: é a própria voz da biblioteca. Não clonar a referência em outra ferramenta, porque a voz é de um locutor real. Se ela sair da biblioteca, avisar o dono em vez de trocar por uma parecida.

## Vozes do Tonho e da vó (Google, provisórias)
Criadas em 01/01/2027 só para as falas dos personagens. O dono ainda não aprovou: perguntar antes de usar num vídeo final. Como gerar: `.claude/rules/voz-google.md`.
- Tonho: `voice_34hu3dm3cp6c`
- Vó: `voice_tl6t0f3uupr1` (pode soar jovem demais, cerca de 40 anos em vez de 70)
