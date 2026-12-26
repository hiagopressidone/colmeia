#!/usr/bin/env python3
"""Pré-voo de vídeo — Sistema Colmeia (edição pública).

Confere um arquivo de vídeo antes da publicação e devolve um relatório
simples de aprovado/reprovado, no espírito da cadeia de selos da
Colmeia: quem produz não aprova o próprio trabalho — a ferramenta
confere.

Uso:
    python3 pre-voo.py video.mp4 [--min-dur 50] [--max-dur 100]
                       [--vertical] [--loudness-min -20] [--loudness-max -10]

Requer ffmpeg/ffprobe no PATH. Sem dependências Python.
"""
import argparse, json, subprocess, sys

def probe(path):
    out = subprocess.run(['ffprobe','-v','quiet','-print_format','json',
                          '-show_format','-show_streams', path],
                         capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError('ffprobe não conseguiu ler o arquivo')
    return json.loads(out.stdout)

def loudness(path):
    out = subprocess.run(['ffmpeg','-i',path,'-af','loudnorm=print_format=json',
                          '-f','null','-'], capture_output=True, text=True)
    txt = out.stderr
    i = txt.rfind('{')
    if i < 0: return None
    try: return float(json.loads(txt[i:txt.rfind('}')+1])['input_i'])
    except Exception: return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('--min-dur', type=float, default=0)
    ap.add_argument('--max-dur', type=float, default=10**9)
    ap.add_argument('--vertical', action='store_true')
    ap.add_argument('--loudness-min', type=float, default=-22)
    ap.add_argument('--loudness-max', type=float, default=-8)
    a = ap.parse_args()

    checks = []
    try:
        info = probe(a.video)
    except Exception as e:
        print(f'REPROVADO — {e}'); return 1
    dur = float(info['format'].get('duration', 0))
    v = next((s for s in info['streams'] if s['codec_type']=='video'), None)
    au = next((s for s in info['streams'] if s['codec_type']=='audio'), None)

    checks.append(('vídeo presente', v is not None))
    checks.append(('áudio presente', au is not None))
    checks.append((f'duração {dur:.1f}s dentro de [{a.min_dur}, {a.max_dur}]',
                   a.min_dur <= dur <= a.max_dur))
    if v:
        w, h = int(v['width']), int(v['height'])
        checks.append((f'resolução {w}x{h}', w >= 720 and h >= 720))
        if a.vertical:
            checks.append(('vertical 9:16 (ou próximo)', h > w and abs(w/h - 9/16) < 0.06))
    if au:
        lufs = loudness(a.video)
        if lufs is not None:
            checks.append((f'loudness {lufs:.1f} LUFS dentro de [{a.loudness_min}, {a.loudness_max}]',
                           a.loudness_min <= lufs <= a.loudness_max))
        else:
            checks.append(('loudness não medida (ffmpeg sem loudnorm?)', False))

    ok = all(c[1] for c in checks)
    for nome, passou in checks:
        print(('✅' if passou else '❌'), nome)
    print('SELO DE PRÉ-VOO:', 'APROVADO' if ok else 'REPROVADO')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
