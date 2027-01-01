# Canal Reino Narrado: voz fixa

Aplica-se a qualquer vídeo, Short ou narração do canal Reino Narrado. O resto deste repositório não usa estas regras.

Exceção escolhida pelo dono: a série do Pavio usa a voz "Ana Dias" (ver `reino-narrado/series/pavio.md`).

Voz do Gemini (pedido do dono, 01/01/2027): com a chave do Gemini dele, a narração pode ser feita com a voz "Charon" do modelo `gemini-3.8-flash-tts` (ver `reino-narrado/oitavo-pedestal/gem.py`). Mandar só o texto, porque a voz lê em voz alta qualquer instrução. Tom normal: cerca de 105 Hz, por isso `conferir.py` dá "fora da voz do canal". O plano grátis aceita 3 pedidos por minuto. Nunca usar voz de robô nem gravar a chave no repositório, que é público.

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

## Ficha do canal

Tema: lendas e casos reais, com a fórmula "toda a gente conta assim, mas a verdade é outra". Histórias inventadas só quando o dono pedir.

Narrador: sério, calmo e próximo, fala com "você". Frases curtas e pausa antes da revelação. Desconfia da lenda: "Dizem que..." e depois o que tem prova.

Visual: desenhos 2D originais, escuros, com uma cor forte por cena. Legendas grandes ao centro, com as palavras fortes a vermelho. Etiquetas no topo ("DIZEM QUE...") e carimbos ("MENTIRA", "SEM PROVA").

Estrutura, 30 a 40 segundos:
1. Primeira frase que contraria o que toda a gente pensa ("Esta não é a Annabelle.").
2. A lenda.
3. O que se sabe de verdade.
4. A reviravolta.
5. Uma pergunta fácil, de sim ou não ou de um número ("Comenta o número").

Fecho: sem frase fixa na voz, para não alongar o fim. "No Reino, toda lenda tem um segredo." pode aparecer escrita no ecrã. Se um vídeo prometer uma resposta, o seguinte dá-a no fim.

Nunca:
- Inventar factos ou apresentar lenda como verdade. Confirmar em fontes antes de escrever.
- Mostrar sangue explícito ou vítimas reais de forma realista.
- Trocar a voz ou dizer que foi clonada. De vídeo para vídeo só mudam o texto e a emoção.
- Repetir a mesma capa.

## Temas e títulos (regra do dono, 29/12/2026)

- Antes de sugerir um tema, ler `reino-narrado/temas.md`. Nunca repetir tema, salvo continuação ou pedido do dono. Atualizar a lista a cada vídeo.
- Título com algo que só existe naquele vídeo: nome, lugar, número ou objeto. Se servir para outro vídeo, é genérico: refazer.
- Escrever 5, descartar os genéricos e mostrar os 2 melhores. Não repetir a fórmula do título anterior nem prometer o que o vídeo não mostra.
- Não repetir tema entre canais. Antes de sugerir, ver também a lista da Kenia e Lumi: `git fetch origin claude/eloquent-heisenberg-ptz3up && git show FETCH_HEAD:animacoes/temas.md`. Tema que lá esteja, mesmo só em texto, não se usa aqui, salvo pedido do dono.

## Nada fraco (regra do dono, 29/12/2026)

Antes de mostrar ao dono, reprovar e refazer o que falhar:
- **Título**: abre uma pergunta que só o vídeo responde, sem entregar o final. Genérico ou morno: refazer.
- **Capa**: além das regras de capa acima, mostra algo que não devia estar ali ou o instante antes da descoberta, nunca a resposta. Um foco só, entendida em 1 segundo e em tamanho pequeno. Título e capa completam-se, não repetem a mesma coisa.
- **História**: a primeira frase contraria o que se pensa, cada cena acrescenta algo novo, reviravolta que não se adivinha e final que paga o que o título prometeu. Se der para cortar uma cena sem fazer falta, cortar.
- Curiosidade sem enganar: título e capa só prometem o que o vídeo mostra, e lenda nunca passa por facto.
- Entregar com uma linha a dizer qual é a pergunta que deixa o público curioso. Se não houver, a ideia é fraca: trocar.
