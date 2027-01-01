"""Cena que anda com a rolagem: transforma o vídeo de cada modelo em quadros.

Uso: python3 galeria/quadros.py            (todos os modelos)
     python3 galeria/quadros.py arara      (só um)
Troque o vídeo em galeria/<modelo>/midia/ e rode de novo.
"""
import pathlib
import shutil
import subprocess
import sys

AQUI = pathlib.Path(__file__).parent
CENAS = {'porta-aberta': 'maos', 'prato-do-dia': 'fogo', 'sala-de-luz': 'cuidado', 'arara': 'roupas'}
QUADROS = 48


def duracao(video):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(video)],
                       check=True, capture_output=True, text=True)
    return float(r.stdout)


def monta(slug):
    video = AQUI / slug / 'midia' / f'{CENAS[slug]}.mp4'
    destino = AQUI / slug / 'midia' / 'quadros'
    shutil.rmtree(destino, ignore_errors=True)
    destino.mkdir()
    # o vídeo da clínica já vai e volta; só a ida interessa aqui
    tempo = duracao(video) / (2 if slug == 'sala-de-luz' else 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-t', f'{tempo:.3f}', '-i', str(video), '-vf',
                    f"fps={QUADROS / tempo:.4f},scale='if(gt(iw,ih),1120,720)':-2", '-frames:v', str(QUADROS),
                    '-c:v', 'libwebp', '-quality', '58', str(destino / '%02d.webp')], check=True)
    arquivos = sorted(destino.glob('*.webp'))
    assert len(arquivos) >= QUADROS - 1, f'{slug}: só {len(arquivos)} quadros'
    if len(arquivos) < QUADROS:
        shutil.copy(arquivos[-1], destino / f'{QUADROS:02d}.webp')
    print('OK', slug, sum(a.stat().st_size for a in destino.iterdir()) // 1024, 'KB')


if __name__ == '__main__':
    for s in sys.argv[1:] or CENAS:
        monta(s)
