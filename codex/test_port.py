"""Offline integration test. Synthetic inputs exercise file handling, not artwork quality."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
ENV = {k: v for k, v in os.environ.items() if not k.startswith('PIXELBANANA_')}
ENV.update(OPENBLAS_NUM_THREADS="1", PYTHONIOENCODING="utf-8")


def run(*args):
    subprocess.run(args, check=True, env=ENV)


def main(root):
    def install(*args):
        run(sys.executable, HERE/'install.py', '--dest', root, *args)

    install()
    pb = root/'pixelbanana'/'lab'
    a = root/'pixelbanana-anim'/'lab'
    v = root/'pixelbanana-video-anim'/'lab'
    assert pb.exists() and not a.exists() and not v.exists()
    install('--all')
    for lab in (pb, a, v):
        assert not (lab/'Test').exists()
        assert (lab.parent/'SKILL.md').read_bytes() == (HERE/lab.parent.name/'SKILL.md').read_bytes()
    img = pb/'templates/gemini/exemplars/proven/swordsman_64.png'
    eight = a/'tools/eight.py'
    side = a/'tools/anim.py'
    video = v/'tools/vanim.py'
    run(sys.executable, eight, 'ref', 'demo', img, '--height', '32')
    run(sys.executable, eight, 'prep', 'demo', '--subject', 'swordsman', '--out-px', '2048')
    # Feed the guide images back as stand-ins for generated responses.
    for stage in ('turn', 'walkA'):
        run(sys.executable, eight, 'read', 'demo', stage, '--image',
            a/f'Test/templates/gemini/demo_{stage}.png')
    output = a/'Test/out/eight/demo'
    assert len(list((output/'frames').glob('*.png'))) == 48
    run(sys.executable, side, 'ref', 'side', img, '--height', '32')
    ref = a/'Test/ref/side.png'
    run(sys.executable, side, 'prep', 'side', ref, '--action', 'attack', '--out-px', '2048')
    run(sys.executable, side, 'read', 'side', '--image', a/'Test/templates/gemini/side.png')
    assert (a/'Test/out/anim/side/side.gif').is_file()
    install('--all')
    assert (output/'demo_sheet.png').is_file()
    run(sys.executable, video, 'ref', 'vid', '--pixel', ref)
    run(sys.executable, video, 'grid', 'vid', '--out-px', '2048')
    spec = json.loads((v/'Test/templates/gemini/vid_grid.json').read_text(encoding='utf-8'))
    grid = Image.new('RGB', tuple(spec['cells']), 'magenta')
    dest = v/'Test/out/vanim/vid'
    with Image.open(dest/'ref.png') as sprite:
        for i, (x, y, r, b) in enumerate(spec['frames']):
            f = ImageOps.mirror(sprite) if i % 3 == 2 else sprite
            grid.paste(f, ((x+r-f.width)//2, b-f.height-2), f)
    grid.resize(tuple(spec['size']), Image.Resampling.NEAREST).save(root/'grid.png')
    run(sys.executable, video, 'read', 'vid', '--image', root/'grid.png')
    run('ffmpeg', '-loglevel', 'error', '-loop', '1', '-framerate', '2', '-i',
        dest/'video_start.png', '-t', '8', '-vf', 'scale=1280:720', '-pix_fmt', 'yuv420p', root/'test.mp4')
    run(sys.executable, video, 'pixel', 'vid', '--video', root/'test.mp4', '--fps', '2')
    for phase in ('idle', 'walk'):
        meta = json.loads((dest/phase/'sheet.json').read_text(encoding='utf-8'))
        assert len(meta['rows']) == 8 and meta['frames'] == 8
    assert (dest/'vid_idle_walk.gif').is_file()
    print('PASS: offline Codex port')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        main(Path(tmp).resolve()/'project with spaces'/'skills')
