"""Cena que anda com a rolagem: transforma o vídeo de cada modelo em 48 quadros,
guardados em 4 folhas de 4x3. A folha k tem os quadros k, k+4, k+8..., então a primeira já mostra a cena toda.

Uso: python3 galeria/quadros.py            (todos os modelos)
     python3 galeria/quadros.py arara      (só um)
Troque o vídeo em galeria/<modelo>/midia/ e rode de novo.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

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
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['ffmpeg', '-v', 'error', '-t', f'{tempo:.3f}', '-i', str(video), '-vf',
                        f"fps={QUADROS / tempo:.4f},scale='if(gt(iw,ih),1120,720)':-2", '-frames:v', str(QUADROS),
                        f'{tmp}/%02d.png'], check=True)
        fotos = [Image.open(a).convert('RGB') for a in sorted(pathlib.Path(tmp).glob('*.png'))]
    assert len(fotos) >= QUADROS - 1, f'{slug}: só {len(fotos)} quadros'
    fotos += fotos[-1:] * (QUADROS - len(fotos))
    largura, altura = fotos[0].size
    for k in range(4):
        folha = Image.new('RGB', (largura * 4, altura * 3))
        for casa, foto in enumerate(fotos[k::4]):
            folha.paste(foto, (casa % 4 * largura, casa // 4 * altura))
        folha.save(destino / f'{k + 1}.webp', quality=58, method=5)
    print('OK', slug, sum(a.stat().st_size for a in destino.iterdir()) // 1024, 'KB')


if __name__ == '__main__':
    for s in sys.argv[1:] or CENAS:
        monta(s)
