# Edifício Segredo (Instagram @edificiosegredo)

Minisséries animadas: um prédio brasileiro em que cada apartamento esconde uma história. Regras só deste perfil; as do CLAUDE.md da raiz (Tonho) não valem aqui.

## Voz (fixa, escolhida pelo dono em 30/12/2026)
- Kokoro, voz `pm_alex`, configurada em `voz/voz.json`. Gratuita, licença Apache 2.0. Não usar ElevenLabs nem trocar de voz sem pedido do dono.
- Gerar com `voz/gerar.py` (uma fala por linha; `//` = pausa longa). Números por extenso. Depois transcrever e comparar com o roteiro.

## Fixos
- **Davi**: porteiro novo, 24 anos, cresceu num abrigo. **Dona Célia**: síndica, pulseira de pedra azul, mãe dele (só se revela no episódio 5).
- Três apartamentos por andar; o 304 fica atrás de um armário, no terceiro.
- Episódios de 30 a 45 s: primeira frase já é o mistério, final sempre na hora mais tensa, último episódio puxa a próxima série.
- Não copiar personagens, títulos nem capas de outros perfis. Marcar os vídeos como feitos com IA.

Séries e estados: `temas.md`.

## Vídeo (2D em teste, 30/12/2026; o dono ainda não aprovou)
- Quadrinho 2D desenhado em código: `video/desenhos.js` (personagens e cenários), `video/ep1.js` (cenas e legendas), `video/som.py` (trilha), `video/render.js` (saída 1080x1920).
- Azul e roxo; amarelo só onde está o segredo. A pulseira azul da Dona Célia aparece sempre que a mão dela aparece.
- `python voz/gerar.py <modelos> ep1`, `python video/som.py mix.wav`, `node video/render.js video <temp> mix.wav video/ep1.mp4`. Transcrever o vídeo pronto: efeitos já esconderam uma fala.
