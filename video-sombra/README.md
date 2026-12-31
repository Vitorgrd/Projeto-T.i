# Nessa cidade, ninguém olha para a própria sombra

Série vertical (1080x1920, 24 fps; ep. 1 com 1min27, ep. 2 com 1min37, ep. 3 com 1min14) para TikTok/Reels, em animação 2D com bonecos bobos de olho esbugalhado.

- `video-sombra-ep1.mp4` — vídeo final (a capa é o primeiro quadro e fica meio segundo)
- `video-sombra-ep2.mp4` e `thumb-ep2.png` — episódio 2 e sua capa, também no primeiro meio segundo
- `video-sombra-ep3.mp4` e `thumb-ep3.png` — episódio 3 (final) e sua capa
- `thumb.png` — capa 1080x1920, com título dentro do corte 3:4 do perfil
- `ROTEIRO.md`, `ROTEIRO-EP2.md` e `ROTEIRO-EP3.md` — roteiros, gancho do episódio 2 e sugestão de legenda para o post
- `audio/`, `audio2/` e `audio3/` — narração, falas e efeitos do ElevenLabs, com o tempo de cada palavra
- `src/` — código que gera o vídeo
- `src-3d/` — primeira versão, em 3D (abandonada; não gera o vídeo atual)

## Refazer o vídeo
Copie `audio/` (e `audio2/`, `audio3/`) para uma pasta de trabalho, coloque `Anton.ttf` e `Inter-Black.otf` em `<trabalho>/fonts/` e rode:

    SOMBRA_TRABALHO=<trabalho> PY=python3 src/fazer.sh <trabalho> <saida.mp4>

Para o episódio 2, coloque `EP=2` na frente do comando (usa `planos2.py`, `audio2.py` e `thumb2.py`). Para o 3, `EP=3`: a narração é montada por `edicao3.py` com as falas novas e trechos dos episódios 1 e 2.

- `toon.py`: bonecos, sombras e cenários · `planos.py`: os 32 planos e o cartão final
- `render2d.py`: gera os quadros (`--folha` faz uma folha de miniaturas) · `thumb.py`: capa · `audio.py`: trilha e mixagem · `montar.py`: legendas e montagem

Requer Python 3.11, skia-python, numpy, scipy e ffmpeg.

## Créditos
- Vozes: ElevenLabs — narrador "Lax Whisper", Lia "Shaiane"
- Passos e impacto: ElevenLabs Sound Effects. Música e efeitos de desenho: síntese própria (`src/audio.py`)
- Fontes: Inter e Anton (OFL)
