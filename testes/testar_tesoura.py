# -*- coding: utf-8 -*-
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, 'vwx_perfis'))
import tesoura_calc as T
q = lambda a, b, t=1e-6: abs(a-b) <= t*max(1, abs(b))
# secoes com solucao conhecida
s = T.secao('TQ 50x50x3'); A = 50**2-44**2; I = (50**4-44**4)/12.
assert q(s['A'], A) and q(s['rmin'], math.sqrt(I/A))
s = T.secao('L 50x5'); assert q(s['A'], 475) and 9.6 < s['rmin'] < 9.9      # tabela: cerca de 9,8 mm
s2 = T.secao('2L 50x50x5', 8); assert q(s2['A'], 950) and abs(s2['cx']) < 1e-6 and s2['rmin'] > s['rmin']
s = T.secao('Ue 90x41x12x0,95'); assert q(s['kgm'], 1.433, 1e-2)
for ruim in ('L 50', 'XX 10x2', 'TQ 50x30', 'U 100x50', 'L 5x5x9', 'L -50x5'):
    try: T.secao(ruim)
    except ValueError: pass
    else: raise AssertionError(ruim)
# trelicas: equilibrio global, isostatica em todas as combinacoes, simetria e corte de Ritter
L, U = T.secao('2L 50x5'), T.secao('U 100x50x3')
for tipo in T.TIPOS[:3]:
    for n in range(2, 13):
        for h0 in (0, 400, 1000):
            for v in (0, .8):
                r = T.tesoura(18000, .15, h0, n, tipo, (U, U, L, L), 6000, .2, .25, v)
                qv = (.45+r['peso']*T.G/(18*6))*18*6
                assert q(r['reacao'][1]+r['reacao'][2], qv) and q(r['reacao'][1], r['reacao'][2]) and abs(r['reacao'][0]) < 1e-6
                if v: assert q(sum(r['reacao_vento'][1:]), (.2+r['peso']*T.G/108)*108-.8*108)
                # meio do vao: M = q L2/8 = forca no banzo x altura na cumeeira (no do banzo superior sob carga nodal)
                if tipo == 'Howe' or tipo == 'Pratt':
                    M = qv/18*18**2/8; g = r['g']; k = n-1 if tipo == 'Howe' else None
                    if k is not None:
                        # corte no painel n-1, polo na cumeeira: diagonal e banzo superior passam por ela
                        assert q(r['N'][0][k]*r['altura']/1000, M, 1e-6), (tipo, n, h0)
                assert all(p[-1] > 0 for p in r['pecas'])
r = T.tesoura(12000, .15, 400, 4, 'Pratt', (L, L, L, L), 6000, .2, .25, 0)
assert r['grupos']['Banzo superior']['compressao'] > 0 and r['grupos']['Banzo inferior']['tracao'] > 0
print('tesoura ok', round(r['peso'], 1), 'kg', {k: (round(v['compressao'], 1), round(v['tracao'], 1), round(v['lc']), round(v['lt'])) for k, v in r['grupos'].items()}, [round(a) for a in r['ang']])
# formatos: isostatica, equilibrio global, pecas validas, secoes nos banzos
n_ok = 0; ruins = {}
for f in T.FORMATOS:
    for tipo in T.TIPOS:
        for n in (1, 2, 3, 4, 7, 12):
            for h0 in (0, 500):
                for lan in (0, 3000):
                    try: r = T.tesoura(12000, .25, h0, n, tipo, (U, U, L, L), 5000, .2, .25, .6, formato=f, lant=lan, alt_lant=1500., incl_inf=.1)
                    except ValueError as e: ruins.setdefault((f, tipo), set()).add(str(e)); continue
                    g = r['g']; pp = r['peso']*T.G; qv = .45*12*5+pp; n_ok += 1
                    iz = [k for k, a in enumerate(g['apoios']) if a[1] == 1]; ix = [k for k, a in enumerate(g['apoios']) if a[1] == 0]
                    assert q(sum(r['reacao'][k] for k in iz), qv, 1e-6) and abs(sum(r['reacao'][k] for k in ix)) < 1e-6, (f, tipo, n)
                    # momento global no no 0 com cargas + reacoes
                    F = T.cargas(g, .45+pp/60, 5000); M = sum(g['nos'][k][0]*z[1]-g['nos'][k][1]*z[0] for k, z in F.items())
                    for (a, d), R in zip(g['apoios'], r['reacao']): M += g['nos'][a][0]*R if d else -g['nos'][a][1]*R
                    assert abs(M) < 1e-3
                    assert all(p[-1] > 20 for p in r['pecas']), (f, tipo, n, h0, min(p[-1] for p in r['pecas']))
                    assert len(set((round(x, 3), round(z, 3)) for x, z in g['nos'])) == len(g['nos'])
print('formatos ok', n_ok)
for k, v in ruins.items(): print(k, sorted(v))
# giro: area e inercias; U a 90 aberto para cima; dupla a 180 com as abas frente a frente
u = T.secao('U 100x50x3')
for g in (90, -90, 180):
    v = T.secao('U 100x50x3', 8, None, g); assert q(v['A'], u['A']) and q(v['rmin'], u['rmin'])
    assert q(v['Ix'], u['Iy'] if g != 180 else u['Ix'])
    d = T.secao('2U 100x50x3', 8, None, g); assert q(d['A'], 2*u['A']) and abs(d['cx']) < 1e-6 and q(min(x for p, s in d['polis'][:1] for x, y in p), 4)
v = T.secao('U 100x50x3', 8, None, 90); assert v['ymax'] > -v['ymin'] and v['livre'] == 94      # alma embaixo
assert T.secao('2U 100x50x3', 8, None, 180)['Iy'] > T.secao('2U 100x50x3')['Iy']
x = T.do_catalogo(T.catalogo('GERDAU|W 150x13,0|148x100x4,3x4,9|13,0'), 'W 150x13', False, 8, 90); assert abs(x['ymax']-50) < 1e-6
m = T.secao('TQ 50x50x3'); D = T.secao('U 100x50x3', 8, None, 90); a1 = T.tesoura(12000, .15, 800, 5, 'Pratt', (D, D, m, m), 6000, .2, .25, 0); a2 = T.tesoura(12000, .15, 800, 5, 'Pratt', (u, u, m, m), 6000, .2, .25, 0)
assert a1['pecas'][5][-1] > a2['pecas'][5][-1]      # montante entra no U
print('giro ok')
# pontas: perfil proprio so nos montantes de apoio e do lanternim; U a 90 abre para o meio dos dois lados
X = T.secao('U 100x50x3', 8, None, 90); Y = T.secao('TQ 80x80x3')
r = T.tesoura(12000, .3, 600, 4, 'Pratt', (U, U, L, L, X, Y), 5000, .2, .25, 0, lant=3000., alt_lant=1500.)
c = [p for p in r['pecas'] if p[0] == 'Montante de apoio']; l = [p for p in r['pecas'] if p[0] == 'Montante do lanternim']
assert len(c) == 2 and len(l) == 2 and [p[3] for p in sorted(c, key=lambda p: p[1][0])] == [2, 0] and r['grupos']['Montante de apoio']['perfil'] == X['nome'] and r['grupos']['Montante do lanternim']['perfil'] == Y['nome']
b = T.tesoura(12000, .3, 600, 4, 'Pratt', (U, U, L, L), 5000, .2, .25, 0, lant=3000., alt_lant=1500.); assert [p[1:3] for p in b['pecas'] if p[0] == 'Diagonal'] == [p[1:3] for p in r['pecas'] if p[0] == 'Diagonal']
print('pontas ok')
