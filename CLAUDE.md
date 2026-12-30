# Canal @keniaelumi (animacoes/)

## Voz fixa (regra permanente do dono do canal)
- As vozes estão em `animacoes/vozes/vozes.json`; as gravações originais em `animacoes/vozes/kenia.mp3` e `lumi.mp3`. Nunca pedir nova gravação nem trocar de voz.
- Em cada vídeo novo: escrever `FALAS` em `<episodio>/ep.py` → `python vozes.py texto <episodio>` → enviar cada pedido, sem alterar, ao conector do ElevenLabs (`creative_generate_speech`, 1 geração) → guardar em `<episodio>/kenia.mp3` e `lumi.mp3` → `python vozes.py confere <episodio>`. O `render.sh` repete a conferência e para se a voz for outra.
- Só muda o texto. A emoção acompanha a história com marcas no início da fala (`[serious]`, `[softly]`, `[sad]`, `[curious]`, `[excited]`...). Não usar marcas que mudem o timbre ou o sotaque (`[deep voice]`, `[strong X accent]`).
- Não é clonagem: são as próprias vozes do ElevenLabs (Yasmin Alves e Bea) pelo mesmo `voice_id`. Nunca dizer que a voz foi clonada. Se uma ferramenta exigir referência, usar as gravações guardadas.
- Ver os créditos antes (`account_get_usage`, 10.000 por mês). Sem créditos: avisar; não trocar de voz em silêncio.

## Vídeos
- Kenia e Lumi sempre em 2D, as duas no vídeo; cenários da história em 3D.
- Entregar vídeo, capa, título, descrição, tags e comentário para fixar.
- Só factos confirmados. Material real e ilustração sempre identificados na tela.
- Movimento novo em cada vídeo (regra do dono, 29/12/2026): a cada vídeo novo, Kenia e Lumi fazem um movimento ou pose que ainda não fizeram. Nunca só repetir os gestos de sempre. Conferir que se percebe à primeira vista e acrescentar aqui. Já usados: de pé com gestos, pulinhos, mão no cabelo, braços a dançar (danca), sentadas num fardo a balançar os pés e pulo para ficar de pé na revelação (emus, `SENTA` em `ep.py`), celular na mão e virar a tela para o público (rauls, `CEL` em `ep.py`), Kenia a tapar os olhos, os ouvidos e a boca e Lumi com a mão na testa (guerra, `REAC` em `ep.py`).

## Capas (regra permanente do dono do canal)
- Sem palavras: em `capa.py`, os dois textos ficam `''`. Kenia e Lumi grandes, assustadas ou com a emoção da história.
- Cenário feito só para a capa (última cena do `world.js`, ver `roanoke`), nunca um quadro qualquer do vídeo.
- Antes de entregar, analisar como especialista: um foco só, fundo e meninas bem separados, cores em contraste, nada importante tapado, e ainda se entende com 180 px de largura. Se falhar, refazer.
- Mudar sempre o tipo da capa: nunca repetir a composição da anterior (posição das meninas, expressão, cores, o que fica à frente). Ver `MONTA` em `capa.py`. Já usadas: roanoke (as duas em baixo, apavoradas, azul), detetive (objeto gigante à frente, as duas no meio a pensar, vermelho), danca (sapatos vermelhos à frente, Lumi de braço no ar e Kenia ao lado, vultos a dançar, verde e laranja), emus (emu gigante atrás a encarar, as duas a apontar uma para a outra, turquesa), rauls (as duas dentro da tela de um celular, anzol com moeda à frente, amarelo e azul-escuro), guerra (16:9, relógio gigante às 10h59 com soldado em silhueta no meio, uma de cada lado, laranja; `guerra/capa169.py`).

## Ficha do canal (aprovada pelo dono em 29/12/2026)
- Kenia e Lumi são irmãs. Kenia tem 16 anos (a mais velha), Lumi tem 15. São menores: visual, poses e falas sempre adequados à idade.
- **Kenia:** azul, em pixels. Cabelo preto com loiro, presilha em X, olhos azuis, casaco azul, preto e branco, calça larga. Curiosa e desconfiada, põe-se na história ("Eu não passava lá!", "Eu votava nela!"). Costuma dizer "Tô arrepiada!".
- **Lumi:** roxo. Cabelo preto cacheado com mechas brancas, fones com estrela, colar de cruz, mangas às riscas, correntes na calça. Assusta-se fácil e diz o que pensa ("Eu saía correndo!", "Hoje eu durmo de luz acesa"). Costuma dizer "Que medo!", "Meu Deus!" e, quando conta, "Calma!".
- As falas acima são hábitos, não bordões obrigatórios: não repetir em todos os vídeos.
- **Estrutura:** 1) a primeira frase já traz o mais surpreendente; 2) uma conta e a outra faz perguntas curtas, trocando de papel entre vídeos; 3) lugar e data cedo; 4) virada ou o que se sabe de verdade perto do fim; 5) quem perguntou fecha.
- **Final fixo na forma, variável no texto:** pergunta ou reação ligada ao assunto + pedido de comentário + convite para seguir usando algo do próprio vídeo. Ex.: Roanoke "Segue a gente, antes que a gente suma também!"; Operação Prato "Segue a gente, e deixa a luz acesa!". Em tragédias, final sóbrio, sem brincadeira.
- **Nunca:** Kenia ou Lumi em 3D ou só uma no vídeo; trocar as vozes; inventar facto ou tratar teoria como verdade (caso inventado leva aviso na tela); piada com tragédia; capa com palavras ou montagem repetida.

## Temas e títulos (regra do dono, 29/12/2026)
- Antes de sugerir um tema, ler animacoes/temas.md. Nunca repetir tema, salvo continuação ou pedido do dono. Atualizar a lista a cada vídeo.
- Título com algo que só existe naquele vídeo: nome, lugar, número ou objeto. Se servir para outro vídeo, é genérico: refazer.
- Escrever 5, descartar os genéricos e mostrar os 2 melhores. Não repetir a fórmula do título anterior nem prometer o que o vídeo não mostra.
- Não repetir tema entre canais. Antes de sugerir, ver também a lista do Reino Narrado: `git fetch origin claude/pensive-dijkstra-e12lbi && git show FETCH_HEAD:reino-narrado/temas.md`. Tema que lá esteja não se usa aqui, salvo pedido do dono ou se lá estiver marcado "não fazer". Máscaras de Chumbo fica neste canal.

## Nada fraco (regra do dono, 29/12/2026)
Antes de mostrar ao dono, reprovar e refazer o que falhar:
- **Título**: abre uma pergunta que só o vídeo responde, sem entregar o final. Genérico ou morno: refazer.
- **Capa**: além das regras de capa acima, mostra algo que não devia estar ali ou o instante antes da descoberta, nunca a resposta. Entendida em 1 segundo. Título e capa completam-se, não repetem a mesma coisa.
- **História**: o mais surpreendente na primeira frase, cada fala acrescenta algo novo, virada que não se adivinha e final que paga o que o título prometeu. Se der para cortar uma fala sem fazer falta, cortar.
- Curiosidade sem enganar: título e capa só prometem o que o vídeo mostra, e só com factos confirmados. Em tragédias, sóbrio.
- Entregar com uma linha a dizer qual é a pergunta que deixa o público curioso. Se não houver, a ideia é fraca: trocar.
