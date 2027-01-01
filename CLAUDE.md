# Canal "Quem Mandou, Tonho?"

Shorts verticais em português do Brasil: o Tonho (boneco de pano) testa uma ideia ruim, o caramelo acompanha e a vó dá a bronca no fim.

## Voz atual: Google Gemini (pedido do dono em 01/01/2027)
Trocada porque o dono não pode pagar a ElevenLabs. Vale para todas as vozes dos vídeos novos.

- Modelo: `gemini-3.8-flash-tts`, pela API `generativelanguage.googleapis.com`, `languageCode` `pt-BR`.
- Narrador: **Algieba**. Vó Zefa: **Gacrux**. Lobo: **Algenib**. Personagem novo: escolher outra voz pronta e anotar aqui.
- Emoção: marcação curta em inglês antes da frase (`[suspenseful]`, `[excited]`, `[angry]`). Instrução longa não serve: o modelo lê em voz alta.
- Uma chamada por personagem, com uma fala por parágrafo. O narrador sai lento: acelerar cerca de 1,13 vez e limitar as pausas.
- Transcrever e comparar com o roteiro antes de montar.
- A chave nunca entra no repositório, que é público. Se faltar, pedir ao dono pelo formulário seguro.

## Voz anterior: Will, da ElevenLabs (só se o dono pedir)
Confirmada pelo dono do canal em 28/12/2026. Esta regra é do canal do Tonho. O Reino Narrado usa esta mesma voz, com regras próprias na branch dele; Kenia e Lumi e O Rei Calado têm outras vozes. De um vídeo para outro mudam só o texto e a emoção.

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

## Ficha do canal
Aprovada pelo dono em 29/12/2026. Os nomes Farofa e Vó Zefa e o bordão do Tonho valem a partir do próximo roteiro novo.

**Personagens**
- **Tonho**: boneco de pano com enchimento de algodão, cabelo ruivo espetado, costura na testa, olhos de botão, camisa xadrez e macacão verde-azulado. Otimista, só tem ideia ruim. O narrador fala com ele como "você".
- **Farofa, o caramelo**: vira-lata mais esperto que o Tonho. Não fala. Na primeira menção dizer "o Farofa, seu caramelo", para quem não conhece o canal.
- **Vó Zefa**: coque branco, vestido roxo, avental e chinelo na mão. Brava, resolve tudo e dá a bronca.
- **Convidados**: Capitão Marmita, Dona Trovoada, Barão Boleto (vilão) e Cara de Retalho (vilão que virou costureiro de pano de prato).

**Bordões**
- Tonho, logo antes de dar errado: "Relaxa, eu sou de pano!"
- Vó Zefa, sempre no fim: "Quem mandou, Tonho?"

**Estrutura (30 a 40 segundos)**
1. A primeira frase já coloca "você" no problema.
2. O Tonho solta o bordão, tenta e piora tudo, com um fato real no meio.
3. A vó aparece ou resolve.
4. "Quem mandou, Tonho?" e uma pergunta para os comentários.

**Capas**: sem palavras, com os personagens grandes.

**Nunca**: sangue ou violência realista; personagem de marca (criar versão própria); fato científico inventado; voz diferente das listadas acima.

## Temas e títulos (regra do dono, 29/12/2026)
- Antes de sugerir um tema, ler `temas.md`. Nunca repetir tema, salvo continuação ou pedido do dono. Atualizar a lista a cada vídeo.
- Título com algo que só existe naquele vídeo: nome, lugar, número ou objeto. Se servir para outro vídeo, é genérico: refazer. Ex.: não "Tonho teve uma péssima ideia"; sim "Tonho colocou 12 ovos no micro-ondas".
- Escrever 5, descartar os genéricos e mostrar os 2 melhores. Não repetir a fórmula do título anterior nem prometer o que o vídeo não mostra.

## Nada fraco (regra do dono, 29/12/2026)
Antes de mostrar ao dono, reprovar e refazer o que falhar:
- **Título**: abre uma pergunta que só o vídeo responde, sem entregar o final. Genérico ou morno: refazer.
- **Capa**: mostra o instante antes do desastre ou algo que não devia estar ali, nunca o final. Um foco só, emoção clara, entendida em 1 segundo e em tamanho pequeno. Sem palavras. Título e capa se completam, não repetem a mesma coisa.
- **História**: problema na primeira frase, algo em jogo, cada cena piora a anterior, virada que não se adivinha e final que paga o que o título prometeu. Se der para cortar uma cena sem fazer falta, cortar.
- Curiosidade sem enganar: título e capa só prometem o que o vídeo mostra.
- Entregar com uma linha dizendo qual é a pergunta que deixa o público curioso. Se não houver, a ideia é fraca: trocar.

## Vozes do Tonho e da vó (Google, provisórias)
Criadas em 01/01/2027 só para as falas dos personagens. O narrador continua a ser o Will. O dono ainda não aprovou: perguntar antes de usar num vídeo final. Como gerar: `.claude/rules/voz-google.md`.
- Tonho: `voice_34hu3dm3cp6c`
- Vó: `voice_tl6t0f3uupr1` (pode soar jovem demais, cerca de 40 anos em vez de 70)
