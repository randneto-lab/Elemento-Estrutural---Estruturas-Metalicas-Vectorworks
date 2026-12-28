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
for tipo in T.TIPOS:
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
