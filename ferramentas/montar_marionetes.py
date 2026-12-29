# -*- coding: utf-8 -*-
"""Junta calculo (Python puro), catalogos (dados/*.csv) e no, num arquivo unico para colar na Marionete:
python ferramentas/montar_marionetes.py"""
import csv, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
num = lambda s: float(s.replace(',', '.'))


def ler(n):
    with open(os.path.join(R, 'dados', n), encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter=';'))


A, G = ler('arcelormittal.csv'), ler('gerdau_w_hp.csv')
CAT = ['ARCELORMITTAL|%s|%s|%s' % (r['perfil'], r['secao'], r['kg_m']) for r in A]
CAT += ['GERDAU|%s|%s|%s' % (r['perfil'], 'x'.join(r[c] for c in ('d_mm', 'bf_mm', 'tw_mm', 'tf_mm')), r['kg_m']) for r in G]
rot = lambda fab, r: '%s - %s kg/m (%s)' % (r['perfil'], r['kg_m'], fab)


def lista(alma):
    """perfis usuais em tesoura; os demais do catalogo entram pelo campo Outro perfil"""
    o = []
    for r in A:
        m = [num(x) for x in r['perfil'].split(' ', 1)[1].replace(' ', '').split('x')]; f = r['familia']; e = m[-1]
        if f == 'Cantoneira metrica': s = m[0] <= 65 and e <= 6 if alma else m[0] >= 45 and 4 <= e <= 10
        elif f == 'Cantoneira polegada': s = 25 <= m[0] <= 64 and 3 <= e < 7 if alma else 50 <= m[0] <= 102 and 4 <= e < 10
        elif f == 'U laminado': s = not alma
        elif e == 2.25: s = False
        elif f == 'U dobrado': s = m[:2] in ([50, 25], [75, 40], [100, 40], [100, 50]) if alma else m[:2] in ([100, 40], [100, 50], [127, 50], [150, 50], [150, 60])
        else: s = m[:2] in ([75, 40], [100, 40], [100, 50]) if alma else m[:2] in ([100, 50], [127, 50], [150, 50], [150, 60])
        if s: o.append(rot('Arcelor', r))
    if not alma: o += [rot('Gerdau', r) for r in sorted(G, key=lambda r: num(r['kg_m'])) if num(r['kg_m']) <= 33]
    return o


def tamanho(t):
    """tamanho aproximado do que o Vectorworks grava no campo NodeDef_OIPControls do objeto (maximo 32767); medido no Vectorworks: 93 % desta conta"""
    import re
    n = 60
    for v, resto in re.findall(r"^\t(\w+) = Marionette\.OIPControl\((.*)\)$", t, re.M):
        n += 270+len(resto.split("'")[1])
        q = re.search(r"\[.*\]", resto)
        if q: n += sum(30+len(x) for x in eval(q.group(0)))
    return n


def embutir(nome):
    """modulo de calculo com o recuo de dentro do RunNode"""
    out = []
    for l in open(os.path.join(R, 'vwx_perfis', nome), encoding='utf-8').read().split('\n'):
        if l.startswith('# -*-'): continue
        n = len(l)-len(l.lstrip(' '))
        out.append('\t'+'\t'*(n//4)+' '*(n % 4)+l.lstrip(' ') if l.strip() else '')
    return '\n'.join(out).rstrip()


LB, LA = lista(False), lista(True)
LP = [rot('Gerdau', r) for r in G]
LP += [rot('Arcelor', r) for r in A if r['familia'] == 'U laminado' or (r['familia'] in ('U dobrado', 'U enrijecido') and num(r['perfil'].split(' ')[1].split('x')[0]) >= 100
       and num(r['perfil'].split(' ')[1].split('x')[1]) >= 50 and not r['perfil'].endswith('x2,25'))]
LP += [rot('Arcelor', r) for r in A if r['familia'] == 'Cantoneira metrica' and num(r['perfil'].split(' ')[1].split('x')[0]) >= 50 and num(r['perfil'].split('x')[1]) >= 5]
LV = [rot('Gerdau', r) for r in sorted(G, key=lambda r: num(r['kg_m'])) if num(r['kg_m']) <= 90 and not r['perfil'].startswith('HP')]
LT = [rot('Arcelor', r) for r in A if r['familia'] in ('U enrijecido', 'U dobrado') and num(r['perfil'].split(' ')[1].split('x')[0]) >= 75 and num(r['perfil'].split(' ')[1].split('x')[1]) >= 40 and not r['perfil'].endswith('x2,25')]
LC = ['BR %s - %s kg/m' % (('%g' % d).replace('.', ','), ('%.2f' % (3.14159*d*d/4*7.85e-3)).replace('.', ',')) for d in (9.5, 12.7, 15.9, 19.1, 22.2, 25.4)]
LC += [rot('Arcelor', r) for r in A if r['familia'] == 'Cantoneira metrica' and 40 <= num(r['perfil'].split(' ')[1].split('x')[0]) <= 75 and num(r['perfil'].split('x')[1]) <= 6]
acha = lambda L, p: [i for i, x in enumerate(L) if x.startswith(p+' -')][0]
TE = ler('telhas.csv')
CT = ['|'.join(r[k] for k in ('fabricante', 'modelo', 'util_mm', 'altura_mm', 'passo_mm', 'espessura_mm', 'kg_m2')) for r in TE]
RT_ = ['%s %s - %s mm - %s kg/m2' % (r['fabricante'], r['modelo'], r['espessura_mm'], r['kg_m2']) for r in TE]
TROCA = (('#LISTA_TELHA#', repr(['Medidas digitadas']+RT_)), ('#LISTA_TELHA_LAT#', repr(['Igual a cobertura']+RT_)), ('#TELHAS#', '\n'.join(CT)), ('\t#CALCULO#', embutir('tesoura_calc.py')), ('\t#CALCULO_PILAR#', embutir('pilar_calc.py')), ('\t#CALCULO_GALPAO#', embutir('galpao_calc.py')), ('\t#CALCULO_FECHAMENTO#', embutir('fechamento_calc.py')), ('#LISTA_VIGA#', repr(LV)), ('#LISTA_TERCA#', repr(LT)), ('#LISTA_CONTRA#', repr(LC)), ('#PADRAO_VIGA#', str(acha(LV, 'W 310x32,7'))),
         ('#PADRAO_TERCA#', str(acha(LT, 'Ue 150x60x20x2'))), ('#PADRAO_LONGA#', str(acha(LT, 'Ue 127x50x17x2'))), ('#PADRAO_CONTRA_L#', str(acha(LC, 'L 40x4'))), ('#CATALOGO#', '\n'.join(CAT)), ('#LISTA_BANZO#', repr(LB)), ('#LISTA_ALMA#', repr(LA)), ('#LISTA_PILAR#', repr(LP)),
         ('#PADRAO_BANZO#', str(acha(LB, 'L 50x5'))), ('#PADRAO_ALMA#', str(acha(LA, 'L 40x4'))), ('#PADRAO_PILAR#', str(acha(LP, 'U 150x50x3'))))
for no, saida in (('tesoura_no.py', 'tesoura_metalica.py'), ('pilar_no.py', 'pilar_metalico.py'), ('galpao_no.py', 'galpao.py'), ('fechamento_no.py', 'telhas_e_calhas.py')):
    t = open(os.path.join(R, 'marionetes', no), encoding='utf-8').read()
    assert t.count('\t#CALCULO#') == 1
    for a, b in TROCA: t = t.replace(a, b)
    compile(t, saida, 'exec')
    assert tamanho(t) < 33000, tamanho(t)
    with open(os.path.join(R, 'marionetes', saida), 'w', encoding='utf-8', newline='\n') as f: f.write(t)
    print(saida, len(t), 'campo', tamanho(t))
print('listas', len(LB), len(LA), len(LP), 'catalogo', len(CAT))
