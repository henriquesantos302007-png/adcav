# 3D e realista

Voz, legenda, manchete, sons, etiquetas, balões, provas e revisão são os mesmos do 2D. Só muda o que aparece atrás.

## 3D (`"visual": "3d"`)
Grátis. Demora cerca de 1 min 30 s para renderizar 20 s de vídeo. Na primeira vez baixa o Three.js sozinho.

A cena monta o mundo e devolve só o texto que vai por cima (ou `''`):

```js
CENAS.porta = ({t,k,desde}) => { cenario.cozinha(); tonho3({x:-.5, t, olho:'susto'}); camera3({k,t}); return etiqueta('NHEC!', 800, 800, desde('range')); };
```

- 1 unidade = 1 metro. Chão em y 0. O personagem olha para a câmera (+z). Tonho tem 1,8 de altura, a vó 1,8, o caramelo 1.
- Personagens: `tonho3`, `vo3`, `caramelo3`. Opções: `x y z s t`, `vira` (graus; 90 = perfil para a direita), `inclina`, `tomba`, `amassa`, `olho`, `bocaT`, `olhar` (-1 a 1), `cabeca`. Tonho e vó: `bE bD` (braço para o lado, 0 a 150) e `frenteE frenteD` (braço para a frente). Tonho: `anda`. Caramelo: `corre lingua`. Vó: `temChinelo`. As expressões têm os mesmos nomes do 2D.
- Cenários: `cenario.cozinha()`, `quarto(noite)`, `campo()`, `rua(noite)`, `escola()`, `mercado()`, `praia(t)`, `onibus(t)` (a rua passa na janela), `banheiro()`, `estudio(cor)` para capa e fato curioso. Chamar um por cena, sempre.
- Objeto: `objeto('nome', () => grupo(...peças), {x,y,z,s,vira,inclina,tomba})`. Peças: `cx(l,a,p,cor,[x,y,z],tipo)` caixa, `esf(raio,...)`, `cil(raioCima,raioBaixo,altura,...)`, `cap(raio,comprimento,...)`, `arco`. Tipos: `liso`, `pano`, `brilho`, `luz`. O `nome` guarda o modelo: mudou a forma, mudar o nome.
- Câmera: `camera3({de,para,olha,olhaFim,k,t,treme})`. Padrão: `de:[0,1.5,6], olha:[0,1,0]`. Para descer o desenho e livrar a legenda, subir o `y` de `olha`.
- `tela(x,y,z)` dá o ponto na tela, para prender balão ou etiqueta (chamar depois de `camera3`). `pulo3(segundos, altura)` dá `{y, amassa}`.
- As peças 2D de personagem e fundo não combinam com o 3D: não misturar.

## Realista (`"visual": "realista"`)
Parece filmado, com bonecos de pano de verdade. **Nunca usar rosto, nome ou voz de pessoa real.**

Referências fixas no Canva do dono, para os personagens saírem sempre iguais:
- Tonho: `MAHfbLx7pUo`
- Vó Zefa: `MAHfbMSR_1c`
- Tonho com o caramelo: `MAHfbDb_xSg`

Passos:
1. Uma foto por cena com `generate-image` do Canva: `PORTRAIT_9_16` e, em `imageReferences`, a referência de **cada** personagem da cena. Mandar todas no mesmo turno. Prompt em inglês com: "Photorealistic vertical photograph", "exactly the same ... from the reference image", o lugar, a ação já acontecendo, a emoção do rosto, "keep the top third of the frame as plain wall or sky", "no text, no logos, no people".
2. Ver cada uma com `get-generate-image-job`. Refazer só se o personagem mudou, sobrou membro ou apareceu letra.
3. Baixar: o Canva devolve só miniatura, e a folha de fotos `DAHfbCWNZY4` ("Skill yt-video: folha de fotos") resolve. Ela tem 20 páginas de 1080x1920 que se reaproveitam a cada vídeo:
   1. `read-design` com `open_transaction: true` e `fields: ["page_metadata"]`: dá o id de cada página;
   2. um `edit-design-v2` só, com um `set_background({page_id, media_id})` por foto, da página 1 em diante;
   3. `edit-design-v2` com `finalize: "commit"`;
   4. `export-design` em `jpg`, 1080x1920, `quality` 92, com `pages` só das páginas usadas;
   5. `curl` de cada endereço para `fotos/` na pasta do vídeo. Testado em 01/01/2027, com `export-download.canva.com` liberado no ambiente `adcav`.
4. Movimento: `foto(...)` faz câmera lenta e serve para quase tudo. Para a primeira cena e a virada, dá para gerar um clipe de 5 s com `create-video` do Canva, `engine: h3max`, a foto como referência e `audio.mode: none`, e guardar em `clipes/`. Ainda não foi testado. Outro motor do Canva pede o aviso e o sim do dono.

```js
CENAS.porta = ({t,k,desde}) => foto('porta.jpg', k, {z0:1.05, z1:1.25, y1:.4, t}) + poeira(t) + sombraTopo() + etiqueta('NHEC!', 800, 900, desde('range'));
CENAS.virada = ({t}) => clipe('virada.mp4', t) + sombraTopo();
```

- `foto(arquivo, k, {z0,z1,x0,x1,y0,y1,t,treme})`: zoom de `z0` a `z1`; `x` e `y` de -1 a 1 dizem para que lado a câmera vai. Alternar o sentido entre cenas.
- Duas fotos na mesma cena (antes e depois da palavra): `desde('abriu') > 0 ? foto('b.jpg',k) : foto('a.jpg',k)`.
- `sombraTopo()` sempre, para a legenda se ler.
- Capa: a melhor foto com o texto por cima.

Se a cena realista puder ser confundida com algo que aconteceu de verdade, avisar o dono para marcar "conteúdo alterado ou sintético" ao postar. Boneco de pano andando sozinho é claramente irreal.
