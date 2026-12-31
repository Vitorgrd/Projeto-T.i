# A Vingança da Aranha

Série em 3 episódios para TikTok e Reels (1080x1920, 24 fps, animação em 12 poses/s, estilo stop-motion).

| Episódio | Título | Duração |
|---|---|---|
| 1 | Sugada! | 1:06 |
| 2 | O Plano | 1:02 |
| 3 | Vingança | 1:01 |

- `videos/`: episódios prontos e capas
- `src/roteiro.py`: falas e pausas
- `src/vozes.py`: dublagem com Chatterbox Multilingual (MIT), a partir de vozes sintéticas do Kokoro (Apache-2.0)
- `src/som.py`: efeitos e trilha, todos sintetizados por código, e tempos de cada plano
- `src/core.py`, `film.py`, `planos.py`: personagens, texturas, cenários, luz e animação (Blender/Cycles)
- `src/pos.py`: brilho, legendas, títulos e vídeo final

Para refazer: `pip install bpy numpy scipy pillow soundfile`, `python src/som.py` (dentro de `src`) e `src/render.sh PASTA_DOS_QUADROS 1 2 3`.
