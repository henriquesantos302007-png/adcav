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
