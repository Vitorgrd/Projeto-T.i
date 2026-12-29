# Nessa cidade, ninguém olha para a própria sombra — Episódio 1

Curta vertical (1080x1920, 24 fps) para TikTok/Reels, renderizado em 3D no Blender (Cycles).

- `video-sombra-ep1.mp4` — vídeo final
- `ROTEIRO.md` — roteiro, gancho do episódio 2 e sugestão de legenda para o post
- `src/` — código que gera o vídeo

## Créditos
- Personagens e captura de movimento: [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox) (licença MIT)
- Vozes: ElevenLabs — narrador "Lax Whisper", Lia "Shaiane"
- Passos e impacto: ElevenLabs Sound Effects. Trilha: síntese própria (`src/audio.py`)
- Fontes: Inter e Anton (OFL)

## Refazer o vídeo
1. `src/conv.py` e `src/anim2npz.py`: convertem os FBX do Rocketbox (ajuste os caminhos no topo).
2. `src/textures.py <lib>/tex`: gera as texturas da cidade.
3. `src/render.py s01 --res .8 --spp 7 --out <pasta>/s01`: renderiza um plano (`s01` a `s32`, em `src/shots.py`).
4. `src/audio.py <pasta de áudio>` e `src/montar.py <trabalho> <quadros> <saida.mp4>`: mixagem e montagem.

Requer Python 3.11, `bpy==4.5.18`, numpy, scipy, pillow e ffmpeg.
