#!/bin/bash
# Installeert alles wat Ooki nodig heeft (draai in de map van de repo)
set -e; cd "$(dirname "$0")"
pip install --break-system-packages -q cairocffi opencv-python-headless kokoro-onnx soundfile sherpa-onnx
which ffmpeg >/dev/null || { pip install --break-system-packages -q imageio-ffmpeg; ln -sf "$(python3 -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg; }
mkdir -p voice ~/.fonts
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s voice/$f ] || curl -fsSL -o voice/$f $B/$f; done
[ -d voice/sherpa-onnx-whisper-base.en ] || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C voice
fc-list | grep -q "Comic Relief" || { curl -fsSL -o ~/.fonts/ComicRelief-Bold.ttf https://github.com/google/fonts/raw/main/ofl/comicrelief/ComicRelief-Bold.ttf; fc-cache -f; }
fc-list | grep -q "Comic Relief" && echo "Ooki klaar"
