# Nessa cidade, ninguém olha para a própria sombra — Episódio 1

Curta vertical (1080x1920, 24 fps, 1min28) para TikTok/Reels, em animação 2D com bonecos bobos de olho esbugalhado.

- `video-sombra-ep1.mp4` — vídeo final (a capa aparece no último meio segundo, para escolher no TikTok)
- `thumb.png` — capa 1080x1920, com título dentro do corte 3:4 do perfil
- `ROTEIRO.md` — roteiro, gancho do episódio 2 e sugestão de legenda para o post
- `audio/` — narração, falas e efeitos do ElevenLabs, com o tempo de cada palavra
- `src/` — código que gera o vídeo
- `src-3d/` — primeira versão, em 3D (abandonada; não gera o vídeo atual)

## Refazer o vídeo
Copie `audio/` para uma pasta de trabalho, coloque `Anton.ttf` e `Inter-Black.otf` em `<trabalho>/fonts/` e rode:

    SOMBRA_TRABALHO=<trabalho> PY=python3 src/fazer.sh <trabalho> <saida.mp4>

- `toon.py`: bonecos, sombras e cenários · `planos.py`: os 32 planos e o cartão final
- `render2d.py`: gera os quadros (`--folha` faz uma folha de miniaturas) · `thumb.py`: capa · `audio.py`: trilha e mixagem · `montar.py`: legendas e montagem

Requer Python 3.11, skia-python, numpy, scipy e ffmpeg.

## Créditos
- Vozes: ElevenLabs — narrador "Lax Whisper", Lia "Shaiane"
- Passos e impacto: ElevenLabs Sound Effects. Música e efeitos de desenho: síntese própria (`src/audio.py`)
- Fontes: Inter e Anton (OFL)
