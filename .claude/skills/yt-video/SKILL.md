---
name: yt-video
description: >-
  Faz um Short 2D completo do canal a partir só do tema: pesquisa nas redes, julga se o tema é forte,
  escreve, narra, desenha, monta, revisa e entrega vídeo, capa, título, descrição, tags e hora de postar.
  Usar sempre que o dono mandar um tema ou ideia de vídeo, ou disser "faz um vídeo", "vídeo 2D",
  "estilo 2D", "faz um Short sobre...", mesmo sem citar a skill.
---

# yt-video

O dono manda o tema e recebe o vídeo pronto. **Não fazer perguntas no caminho**: decidir, seguir e explicar na entrega. Parar só se faltar algo que só ele pode dar (chave, pagamento) ou se o tema não puder ser feito.

A voz, os personagens e o idioma estão no `CLAUDE.md` e mandam sobre esta skill. Estilo sem indicação = 2D. Outro estilo (3D, realista) exige gerador pago: dizer o preço e esperar o sim antes de gastar.

Avisar o dono em uma linha ao terminar a pesquisa, com o tema decidido, e seguir sem esperar resposta.

## 1. Pesquisar o tema

Ver o que já funciona no YouTube, TikTok, Instagram, X e Reddit: que formato domina, que gancho se repete e o que ainda não fizeram.

O vidIQ custa créditos (ver com `vidiq_balance`, que é grátis). Com 20 ou mais, usar estas quatro, uma vez cada (5 créditos cada):
- `vidiq_outliers`: `contentType: short`, `language: pt`
- `vidiq_instagram_tiktok_outlier_search`
- `vidiq_keyword_research`: `mode: research`, `country: BR`
- `vidiq_reddit_trending_post_search` ou `vidiq_x_trending_post_search` (só têm posts em inglês)

Com menos créditos, usar só as primeiras que couberem e completar com `WebSearch` (`site:tiktok.com`, `site:instagram.com`, `site:youtube.com/shorts`, `site:x.com`, `site:reddit.com`), todas no mesmo turno. Dizer na entrega quais redes foram vistas e quais não. Nunca inventar número de views.

Ver também os vídeos do próprio canal, para não repetir tema.

## 2. Dar o veredito

Nota de 0 a 2 em cada um: há procura ou vídeos recentes estourando; dá para entender em 2 segundos; tem consequência visual engraçada; tem virada; dá vontade de comentar.

- **7 a 10, forte:** fazer o tema dele.
- **4 a 6, médio:** manter o tema e trocar o ângulo.
- **0 a 3, fraco:** fazer uma ideia melhor, o mais perto possível do que ele pediu.

Se houver ideia claramente melhor, fazer a melhor e explicar o porquê na entrega com o que a pesquisa mostrou. Entregar um vídeo só. Se ele disse "quero exatamente este", fazer o dele.

Não copiar roteiro, personagem ou arte de outro canal. Nada que uma criança possa imitar e se machucar: o perigo fica no absurdo, e quem se dá mal é o Tonho.

## 3. Escrever

Medidas do vídeo de referência do dono: 45 s, 15 falas, cerca de 130 palavras, corte a cada 3 s.

1. **0 a 3 s:** a cena mais estranha, já acontecendo. Sem saudação nem apresentação.
2. **Até 60%:** uma ação nova por cena. Frases de 4 a 12 palavras. Falar com "você" ou contar do Tonho, sem misturar.
3. **Perto de 60%:** a virada, que muda o sentido do que se viu.
4. **Fim:** chega a vó, "Quem mandou, Tonho?", e uma pergunta de duas opções para os comentários.

Um fato verdadeiro curioso ajuda (no exemplo, o faro do lobo). Conferir em fonte antes de usar; sem fonte, tirar.

## 4. Montar

Criar `videos/<tema-curto>/` com `roteiro.json` e `cenas.js`. Ler [formato.md](formato.md) antes e partir de `exemplo/`. Em seguida, a partir da raiz do repositório:

```bash
V=.claude/skills/yt-video/motor/video.py; P=videos/<tema-curto>
python3 -c "import faster_whisper" || pip install -q faster-whisper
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
- nada cortado, sobreposto ou tapado por etiqueta; rosto sempre visível;
- cada cena tem movimento e é diferente da anterior;
- manchete e legenda sem erro de português;
- a capa se entende em tamanho de selo;
- `revisar` sem nenhuma `FALHA`.

Claude não ouve o áudio: dizer isso e pedir ao dono que escute a voz.

## 6. Título, capa, descrição, tags e hora

- **Título:** escrever dez, ficar com um e mais duas opções. Até 60 caracteres, com o assunto nos primeiros 40, e português com acento. Não contar a virada.
- **Capa:** até três palavras, diferentes do título. Rosto grande com emoção e o objeto estranho. O aplicativo do YouTube pode só deixar escolher um quadro do vídeo no Short: dizer também em que segundo está o melhor quadro.
- **Descrição:** primeira linha com a palavra-chave, uma frase, a pergunta dos comentários e 3 hashtags com `#Shorts`.
- **Tags:** 8 a 12, separadas por vírgula, no máximo 500 caracteres, das mais específicas para as gerais.
- **Hora:** `vidiq_best_time_to_post` com `language: pt` é grátis. A resposta vem em UTC: converter para Brasília (menos 3 h, pode mudar o dia). Dar um dia e uma hora, próximos da data de hoje, e o motivo. É referência de canais em português, não garantia.

## 7. Entregar

Enviar `video.mp4` e `capa.png` com `SendUserFile`, e no texto:

1. **Tema:** forte, médio ou fraco, com o motivo em uma ou duas frases. Se mudou, o que mudou e por quê.
2. **Título**, **descrição** e **tags**, cada um num bloco para copiar.
3. **Quando postar:** dia e hora de Brasília, e por quê.
4. O que não deu para conferir.

Não publicar: quem posta é o dono. Gravar no git o `roteiro.json` e o `cenas.js`, para poder corrigir depois.
