"""Cena que acompanha a rolagem: de um vídeo faz dois, `cena-ida.mp4` e `cena-volta.mp4`.

O site toca a ida quando a pessoa desce e a volta quando ela sobe. Os dois emendam o fim no começo.

Uso: python3 galeria/cenas.py <modelo> <video> [inicio] [segundos]
Ex.: python3 galeria/cenas.py prato-do-dia cozinha.mp4 0 7
"""
import pathlib
import subprocess
import sys

AQUI = pathlib.Path(__file__).parent
EMENDA = 0.8


def monta(slug, video, inicio=0.0, segundos=7.0):
    midia = AQUI / slug / 'midia'
    fim = segundos - EMENDA
    base = (f"[0:v]scale='if(gt(iw,ih),1280,810)':-2,fps=30,split[a][b];"
            f'[a]trim={EMENDA}:{segundos},setpts=PTS-STARTPTS[m];[b]trim=0:{EMENDA},setpts=PTS-STARTPTS[i];'
            f'[m][i]xfade=transition=fade:duration={EMENDA}:offset={fim - EMENDA:.3f},format=yuv420p')
    for nome, extra in (('ida', ''), ('volta', ',reverse')):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(inicio), '-t', str(segundos), '-i', str(video),
                        '-filter_complex', f'{base}{extra}[o]', '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '27',
                        '-g', '10', '-preset', 'slow', '-movflags', '+faststart', str(midia / f'cena-{nome}.mp4')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(midia / 'cena-ida.mp4'), '-frames:v', '1', '-q:v', '4',
                    str(midia / 'cena.jpg')], check=True)
    print('OK', slug, *(f'{(midia / f"cena-{n}.mp4").stat().st_size // 1024} KB' for n in ('ida', 'volta')))


if __name__ == '__main__':
    monta(sys.argv[1], sys.argv[2], *(float(x) for x in sys.argv[3:5]))
