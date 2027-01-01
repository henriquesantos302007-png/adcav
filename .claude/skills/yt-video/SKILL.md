---
name: yt-video
description: >-
  Faz um Short completo do canal, em 2D, 3D ou realista, a partir só do tema: pesquisa nas redes, julga se o tema é forte,
  escreve, narra, desenha, monta, revisa e entrega vídeo, capa, título, descrição, tags e hora de postar.
  Usar sempre que o dono mandar um tema ou ideia de vídeo, ou disser "faz um vídeo", "vídeo 2D",
  "em 3D", "realista", "faz um Short sobre...", mesmo sem citar a skill.
---

# yt-video

O dono manda o tema e recebe o vídeo pronto. **Não fazer perguntas no caminho**: decidir, seguir e explicar na entrega. Parar só se faltar algo que só ele pode dar (chave, pagamento) ou se o tema não puder ser feito.

A voz, os personagens e o idioma estão no `CLAUDE.md` e mandam sobre esta skill. Nada de texto genérico ou com jeito de IA: ler [texto.md](texto.md) antes de escrever qualquer palavra que o público vá ver.

| Ele diz | `visual` | Como é feito | Custo |
|---|---|---|---|
| nada, ou "2D" | `2d` | desenhado por código | grátis |
| "3D" | `3d` | bonecos 3D por código, ver [estilos.md](estilos.md) | grátis |
| "realista" | `realista` | fotos e clipes do Canva, ver [estilos.md](estilos.md) | usa o limite de IA do Canva dele |

Não trocar de estilo em silêncio. Se o realista não puder ser feito (limite do Canva, site bloqueado), dizer o motivo e entregar em 3D.

Avisar o dono em uma linha ao terminar a pesquisa, com o tema decidido, e seguir sem esperar resposta.

## 1. Pesquisar o tema

Ver o que já funciona no YouTube, TikTok, Instagram, X e Reddit: que formato domina, que gancho se repete e o que ainda não fizeram.

Primeiro o que é grátis, sempre:

```bash
Q=.claude/skills/yt-video/motor/pesquisa.py
python3 $Q canal @quemmandou_tonho     # o que o canal já fez e o que rendeu mais
python3 $Q busca "tema em português"   # procura e concorrência; repetir com 2 ou 3 jeitos de dizer
```

E `WebSearch` no mesmo turno, uma por rede: `site:tiktok.com`, `site:instagram.com`, `site:x.com`, `site:reddit.com`.

Depois o vidIQ, só se `vidiq_balance` (grátis) mostrar créditos. Cada uma custa 5:
1. `vidiq_instagram_tiktok_outlier_search`: a única com números de TikTok e Instagram;
2. `vidiq_outliers` com `contentType: short`, `language: pt`: o que está estourando agora;
3. `vidiq_keyword_research` com `mode: research`, `country: BR`: só se o título depender de busca.

Ler `videos/HISTORICO.md` e [ideias.md](ideias.md). Dizer na entrega quais redes foram vistas e quais não. Nunca inventar número de views.

## 2. Dar o veredito

Nota de 0 a 2 em cada um: há procura ou vídeos recentes estourando; dá para entender em 2 segundos; tem consequência visual engraçada; tem virada; é diferente dos últimos vídeos do canal.

- **7 a 10, forte:** fazer o tema dele.
- **4 a 6, médio:** manter o tema e trocar o ângulo.
- **0 a 3, fraco:** fazer uma ideia melhor, o mais perto possível do que ele pediu.

Se houver ideia claramente melhor, fazer a melhor e explicar o porquê na entrega com o que a pesquisa mostrou. Entregar um vídeo só. Se ele disse "quero exatamente este", fazer o dele.

Não copiar roteiro, personagem ou arte de outro canal. Nada que uma criança possa imitar e se machucar: o perigo fica no absurdo, e quem se dá mal é o Tonho.

## 3. Escrever

Escolher um formato de [ideias.md](ideias.md) que não esteja nos 3 últimos vídeos, e a duração: **20 a 28 s** para uma piada, **52 a 59 s** para história com virada. O vídeo de referência do dono tem 45 s; fazer entre 35 e 50 s só se ele pedir.

Cena de 2 a 4 s, sempre com algo mudando. Escrever já o `post.json` (título, capa, descrição, tags, comentário), no formato do exemplo.

1. **0 a 3 s:** a cena mais estranha, já acontecendo. Sem saudação nem apresentação.
2. **Até 60%:** uma ação nova por cena, ligada à anterior por "mas", "só que" ou "por isso". Frases de 4 a 12 palavras. Falar com "você" ou contar do Tonho, sem misturar.
3. **Perto de 60%:** a virada, que muda o sentido do que se viu.
4. **Fim:** chega a vó, "Quem mandou, Tonho?", e uma pergunta de duas opções para os comentários. No vídeo curto, a pergunta vai só na descrição e num comentário fixado.

Um fato verdadeiro curioso ajuda (no exemplo, o faro do lobo). Conferir em fonte antes de usar; sem fonte, tirar.

## 4. Montar

Criar `videos/<tema-curto>/` com `roteiro.json` e `cenas.js`. Ler [formato.md](formato.md) antes e partir de `exemplo/` (2D) ou `exemplo-3d/`. Em seguida, a partir da raiz do repositório:

```bash
V=.claude/skills/yt-video/motor/video.py; P=videos/<tema-curto>
python3 -c "import faster_whisper" || pip install -q faster-whisper
python3 $V texto $P      # frases prontas: trocar todas ANTES de gastar voz
python3 $V voz $P        # uma chamada para o roteiro inteiro
python3 $V tempo $P      # tempo de cada palavra + comparação com o roteiro
python3 $V provas $P     # dois quadros por cena em provas.jpg
python3 $V capa $P       # capa.png
python3 $V render $P     # video.mp4
python3 $V revisar $P    # medidas + revisao.jpg
```

- O Google grátis faz cerca de 10 narrações por dia em cada modelo. Fechar o roteiro antes de gerar a voz. Com a cota acabada, avisar e dar a hora em que volta; não trocar para a ElevenLabs.
- Linhas `DIFERENTE` em `tempo`: erro de escrita parecido com o som é da transcrição. Palavra trocada ou engolida é da voz: gerar de novo uma vez, com MAIÚSCULA ou `<short pause>` na palavra.

## 5. Revisar antes de entregar

Abrir `provas.jpg` e `capa.png` **antes** do render, e `revisao.jpg` depois. Corrigir e repetir até passar:

- a primeira imagem se entende sem som;
- o desenho mostra o que a fala diz, no momento em que diz;
- nada cortado, sobreposto ou tapado por etiqueta; rosto sempre visível e fora do vermelho das provas (botões do YouTube);
- cada cena tem movimento e é diferente da anterior;
- manchete e legenda sem erro de português;
- cada frase e cada título passam no teste de trocar o assunto ([texto.md](texto.md)), e `texto` está limpo;
- a capa se entende em tamanho de selo;
- `revisar` sem nenhuma `FALHA`.

Claude não ouve o áudio: dizer isso e pedir ao dono que escute a voz.

## 6. Título, capa, descrição, tags e hora

Tudo conforme [texto.md](texto.md). Rodar `texto` de novo se algo mudou.

- **Título:** escrever dez, ficar com um e mais duas opções. Até 45 caracteres de preferência, 60 no máximo, e português com acento. Pôr quem assiste na situação. Não contar a virada.
- **Capa:** até três palavras, diferentes do título e tiradas deste vídeo. Rosto grande com emoção e o objeto estranho. Se o Studio no computador não mostrar o envio de capa para Short, ele escolhe um quadro no celular: dizer em que segundo está o melhor.
- **Descrição:** primeira linha com a palavra-chave, uma frase, a pergunta dos comentários e 3 hashtags com `#Shorts`.
- **Tags:** 5 a 8, separadas por vírgula. Ajudam pouco: não gastar pesquisa nelas.
- **Comentário fixado:** a pergunta de duas opções.
- **Hora:** `vidiq_best_time_to_post` com `language: pt` é grátis. A resposta vem em UTC: converter para Brasília (menos 3 h, pode mudar o dia). Dar um dia e uma hora, próximos da data de hoje, e o motivo. É referência de canais em português, não garantia.

## 7. Entregar

Enviar `video.mp4` e `capa.png` com `SendUserFile`, e no texto:

1. **Tema:** forte, médio ou fraco, com o motivo em uma ou duas frases. Se mudou, o que mudou e por quê.
2. **Título**, **descrição** e **tags**, cada um num bloco para copiar.
3. **Quando postar:** dia e hora de Brasília, e por quê.
4. O que não deu para conferir.

Não publicar: quem posta é o dono. Gravar no git o `roteiro.json`, o `cenas.js` e o `post.json` (fotos e clipes não), e acrescentar uma linha a `videos/HISTORICO.md` (criar se não existir) com: data | título | formato | segundos | virada | views. Preencher as views dos anteriores com `pesquisa.py canal` e, a cada 5 vídeos, rever em `ideias.md` o que o canal já mostrou.
