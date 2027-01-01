# Formato de um vídeo

## roteiro.json
- `visual`: `2d` (se faltar), `3d` ou `realista`.
- `voz`, `estilo`: a voz do `CLAUDE.md` e o jeito de falar, curto e em inglês.
- `trilha`: a música. Escolher pelo clima, sem repetir a do vídeo anterior; `false` tira.
  - `travessa` (se faltar): pezinho de ladrão, plano bobo. `correria`: fuga, confusão. `forro`: sanfona, festa, história de família. `suspense`: noite, mistério. `fofa`: cena calma, final carinhoso.
- `volume_trilha` (0.25) e `sobra` em segundos no fim (0.8) são opcionais. A música já abaixa sozinha quando há fala.
- `cenas`: em ordem. Cada uma tem:
  - `id`: o mesmo nome usado em `cenas.js`.
  - `fala`: lida ao pé da letra. `<short pause>` entre cenas já entra sozinho.
  - `manchete`: `[linha branca, linha amarela]`, 1 a 3 palavras por linha. Opcional.
  - `legenda`: `false` quando um balão já mostra a fala.
  - `sons`: `[["ronco", "roncou"]]`, tocados quando a palavra é dita. Palavra vazia (`""`) toca no começo da cena. Um terceiro valor muda o volume: `["porta", "saiu", 0.6]`. O `whoosh` do corte é automático. Há 53 sons em [motor/sons/sons.json](motor/sons/sons.json):
    - gente: `ronco arroto susto grito mordida aplausos`; bichos: `latido miado galo galinha porco pato vaca`;
    - casa: `porta abre_porta rangido batidas campainha telefone prato_quebra talheres fritura descarga gota agua ziper digitando foto alarme relogio caixa`;
    - rua: `buzina sino_bike motor freada sirene trovao fogos`;
    - desenho animado: `pop plim boing pancada chicote assobio whoosh erro`; clima: `suspense` (sobe e estoura na palavra), `rufar`, `fanfarra`.
  - `ambiente`: som de fundo da cena toda: `chuva`, `mar`, `transito` ou `gente`. Opcional.

  Um ou dois sons por cena, só do que se vê. Som em toda palavra vira barulho.

## cenas.js
Uma função por cena, que devolve SVG, e uma `CAPA`:

```js
CENAS.porta = ({t, d, k, desde}) => fundo.quarto(t) + tonho({x:300, y:1700, t}) + etiqueta('NHEC!', 800, 800, desde('range'));
CAPA = () => fundo.raios(0) + tonho({x:400, y:1800, s:1.5, olho:'susto', bocaT:'aberta'});
```

`t` = segundos na cena, `d` = duração, `k` = de 0 a 1, `desde('palavra')` = segundos desde que a palavra foi dita (negativo antes). A palavra tem de estar na fala da cena.

Nada de `Math.random` nem relógio: o mesmo `t` dá sempre o mesmo desenho.

Em 3D e realista o contrato é o mesmo; o que muda está em [estilos.md](estilos.md).

## Palco: 1080x1920
- y 130 a 400: manchete. y 430 a 510: legenda. Não pôr nada ali.
- y 560 a 1750: desenho. Chão em y 1560; pés entre 1640 e 1780.
- Abaixo de 1575 (pés e chão podem) e à direita de x 930 na metade de baixo ficam os botões do YouTube: nada importante. As provas pintam essa área de vermelho.

## Peças (`motor/desenho.js`)
- Personagens: `tonho`, `caramelo` (o Farofa), `vo` (a Vó Zefa). `saltar` e `entraDe` dão peso ao movimento. Opções: `x y s t olho`; Tonho e vó também `bocaT bE bD` (braços: 0 caído, 90 aberto, 150 para cima). Tonho: `anda pulo olhar gira roupa mao`. Caramelo: `corre pulo vira:-1`. Vó: `temChinelo`.
- `olho`: normal, feliz, bravo, susto, triste, fechado. `bocaT`: fala (mexe com a voz; usar em quem está falando), sorriso, riso, aberta, reta, triste, brava, costurada.
- Fundos: `fundo.raios(t,cor,cor)` para espanto, `quarto`, `campo`, `cozinha`, `planta` para fato curioso, `noite`, `rua(t,noite)`, `escola`, `mercado`, `praia`, `onibus` (a rua passa na janela), `banheiro`. Chamar sempre com `t`, para o lugar se mexer. Trocar de lugar ao menos uma vez por vídeo.
- Texto: `etiqueta(txt,x,y,segundos,{cor,letra,tam,gira})`, `balao([linhas],x,y,segundos,{ponta:[dx,dy]})`.
- Movimento: `saltar(segundos, altura, x, chao, desenho)`, `entraDe(t, dx, desenho)`.
- Efeitos: `camera(k,zoom0,zoom1,cx,cy,desenho)`, `g(treme(t),...)`, `lagrimas`, `gotaSuor`, `pop`, `onda(t,hz,amp)`, `entre(a,b,k)`.
- Básicas: `ret`, `bola`, `forma`, `risco`, `membro`, `chinelo`, `olhos`, `boca`, `COR`.

Objeto ou personagem novo: desenhar no `cenas.js` do vídeo com as básicas, sempre com o contorno escuro padrão e cor chapada. Se for voltar em outros vídeos, passar para `desenho.js`.
