# -*- coding: utf-8 -*-
"""Steel frame (LSF) a partir da ferramenta Parede do Vectorworks 2027.
Le comprimento, altura e vaos da parede e cria guias, montantes, ombreiras e vergas com o Elemento Estrutural."""
import vs, math
P = 'StructuralMember'; REC = 'Perfil LSF'
# fabricante: alma do montante, abas, borda, alma interna da guia, aba da guia, chapas (mm); fonte
PERFIS = {
    'SULMODULOS 90': dict(fab='SULMODULOS', bw=90., bf=41., d=12., gi=92., gf=39., t=(.80, .95), fonte='sulmodulos.com.br, montante 90 e guia 90'),
}
CL = {'Guia': 'LSF-Guias', 'Montante': 'LSF-Montantes', 'Ombreira': 'LSF-Montantes', 'Verga': 'LSF-Vergas', 'Montante de verga': 'LSF-Montantes'}
COR = {'LSF-Guias': (150, 170, 190), 'LSF-Montantes': (190, 196, 202), 'LSF-Vergas': (214, 150, 70)}
NIL = vs.Handle(0)
ok = lambda h: bool(h) and h != NIL

def plano(L, H, vaos, p, esp=400., passo_min=45.):
    """pecas do painel em coordenadas da parede (s ao longo, z altura). vaos = [(a, b, soleira, topo)]"""
    bf, gf, bw = p['bf'], p['gf'], p['bw']; f = 1.; o = []; S = []
    vaos = sorted(vaos)
    # guias: a inferior para nas portas
    x = 0.
    for a, b, z0, z1 in vaos:
        if z0 <= 1.: o.append(('Guia', 'h', x, a, gf/2, 0)); x = b
    o.append(('Guia', 'h', x, L, gf/2, 0)); o.append(('Guia', 'h', 0., L, H-gf/2, 180))
    livre = lambda s: all(abs(s-q) >= passo_min for q in S) and not any(a-2*bf-4 < s < b+2*bf+4 for a, b, _, _ in vaos)
    for s in (bf/2, L-bf/2): S.append(s); o.append(('Montante', 'v', s, f, H-f, 0))
    for a, b, z0, z1 in vaos:
        for s_j, s_k in ((a-bf/2, a-1.5*bf), (b+bf/2, b+1.5*bf)):
            o.append(('Ombreira', 'v', s_j, f, z1, 0))                       # apoia a verga
            if bf <= s_k <= L-bf: S.append(s_k); o.append(('Montante', 'v', s_k, f, H-f, 0))
        for lado in (-1, 1): o.append(('Verga', 'h', a-bf, b+bf, z1+bw/2, 0, lado*bf/2))
        n = int(L//esp)
        for i in range(1, n+1):                                              # modulacao mantida sobre a verga e sob a janela
            s = i*esp
            if a-bf/2 < s < b+bf/2:
                if H-f-(z1+bw) > 60: o.append(('Montante de verga', 'v', s, z1+bw, H-f, 0))
                if z0 > 60: o.append(('Montante de verga', 'v', s, f, z0-gf, 0))
        if z0 > 1.: o.append(('Guia', 'h', a, b, z0-gf/2, 180))
    i = 1
    while i*esp < L:
        if livre(i*esp): S.append(i*esp); o.append(('Montante', 'v', i*esp, f, H-f, 0))
        i += 1
    return o

def secao(p, t, guia):
    """contorno da secao, centrado na caixa; retorna pontos e area em mm2 (cantos vivos)"""
    if guia:
        W, h = p['gi']+2*t, p['gf']; q = [(0, 0), (W, 0), (W, h), (W-t, h), (W-t, t), (t, t), (t, h), (0, h)]
    else:
        W, h, d = p['bf'], p['bw'], p['d']; q = [(0, 0), (W, 0), (W, d), (W-t, d), (W-t, t), (t, t), (t, h-t), (W-t, h-t), (W-t, h-d), (W, h-d), (W, h), (0, h)]
    A = abs(sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(len(q))))/2
    return [(x-W/2, y-h/2) for x, y in q], A

def simbolo(p, t, guia, k):
    T = ('%.2f' % t).replace('.', ',')
    n = '%s %s' % (p['fab'], ('U %gx%gx%s' % (p['gi'], p['gf'], T)) if guia else ('Ue %gx%gx%gx%s' % (p['bw'], p['bf'], p['d'], T)))
    q, A = secao(p, t, guia); n += (' - %.2f kg/m' % (A*7.85e-3)).replace('.', ',')      # peso linear visivel no nome do perfil
    if not ok(vs.GetObject(n)):
        vs.BeginSym(n); vs.ClosePoly(); vs.BeginPoly()
        for x, y in q: vs.AddPoint((x*k, y*k))
        vs.EndPoly(); vs.EndSym()
    return n, A*7.85e-3      # kg/m

def classes():
    at = vs.ActiveClass()
    for c, rgb in COR.items():
        if not ok(vs.GetObject(c)):
            vs.NameClass(c); q = tuple(v*257 for v in rgb); vs.SetClUseGraphic(c, True); vs.SetClFillFore(c, q); vs.SetClFillBack(c, q); vs.SetClFPat(c, 2)
    vs.NameClass(at)

def ler_parede(w, k):
    a, b = vs.GetSegPt1(w), vs.GetSegPt2(w); L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L)
    H = vs.GetWallOverallHeights(w); vaos = []; h = vs.FIn3D(w)
    while ok(h):
        if vs.GetTypeN(h) in (15, 86):
            r, p1, p2 = vs.GetObjExtentsInWall(h, w)
            if r:
                s = sorted((q[0]-a[0])*u[0]+(q[1]-a[1])*u[1] for q in (p1, p2)); z0 = vs.GetObjectWallHeight(h, w); z0 = z0[1] if z0[0] else 0.
                alt = vs.Get3DInfo(h)[2] or vs.Get3DInfo(vs.FIn3D(vs.GetObject(vs.GetSymName(h))))[2] if vs.GetTypeN(h) == 15 else vs.Get3DInfo(h)[2]
                vaos.append((s[0]/k, s[1]/k, z0/k, (z0+(alt or 2100*k))/k))
        h = vs.NextObj(h)
    return dict(a=a, u=u, L=L/k, H=(H[0]-H[1])/k, z=H[1]/k, vaos=vaos, esp=vs.GetWallThickness(w)[1]/k)

def registro():
    for n, t, v in (('Painel', 4, ''), ('Fabricante', 4, ''), ('Perfil', 4, ''), ('Funcao', 4, ''), ('Comprimento mm', 1, '0'), ('kg/m', 3, '0'), ('Peso kg', 3, '0'), ('Origem do peso', 4, ''), ('Fonte', 4, '')):
        r = vs.GetObject(REC)
        if not ok(r) or n not in [vs.GetFldName(r, i) for i in range(1, vs.NumFields(r)+1)]: vs.NewField(REC, n, v, t, 0)

def gerar(w, perfil='SULMODULOS 90', t=.95, esp=400., painel='P01'):
    k = float(vs.GetUnits()[3])/25.4; p = PERFIS[perfil]; W = ler_parede(w, k); classes(); registro()
    ue, kue = simbolo(p, t, False, k); gu, kgu = simbolo(p, t, True, k); a, u = W['a'], W['u']; n = (-u[1], u[0]); feitos = []
    pt = lambda s, d: (a[0]+(u[0]*s+n[0]*d)*k, a[1]+(u[1]*s+n[1]*d)*k); br = lambda v, c=3: ('%.*f' % (c, v)).rstrip('0').rstrip('.').replace('.', ',')
    for q in plano(W['L'], W['H'], W['vaos'], p, esp):
        fn, di, x, y, z, ang = q[:6]; lat = q[6] if len(q) > 6 else 0.
        if di == 'h': A, B, z0, z1, comp = pt(x, lat), pt(y, lat), z, z, y-x
        else: A, B, z0, z1, comp = pt(x, -.005), pt(x, .005), y, z, z-y
        z0, z1 = (z0+W['z'])*k, (z1+W['z'])*k      # eixo 3D aberto; o montante tem 0,01 mm de desvio, senao a ferramenta o trata como coluna e muda a altura
        vs.OpenPoly(); vs.BeginPoly3D(); vs.Add3DPt((A[0], A[1], z0)); vs.Add3DPt((B[0], B[1], z1)); vs.EndPoly3D(); l = vs.LNewObj(); vs.SetPolyClosed(l, False); m = vs.SM_FromShape(l); vs.DelObject(l)
        if not ok(m): continue
        g = fn == 'Guia'; pf, km = (gu, kgu) if g else (ue, kue)
        for c, v in (('MemberType', '3'), ('ProfileSymbol', pf), ('ProfileAngle', str(ang)), ('MemberID', painel)): vs.SetRField(m, P, c, v)
        vs.SetClass(m, CL[fn]); vs.SetRecord(m, REC)
        for c, v in (('Painel', painel), ('Fabricante', p['fab']), ('Perfil', pf[len(p['fab'])+1:].split(' - ')[0]), ('Funcao', fn), ('Comprimento mm', str(int(round(comp)))), ('kg/m', br(km, 2)), ('Peso kg', br(km*comp/1000)), ('Origem do peso', 'Calculado pela secao, aco 7,85'), ('Fonte', p['fonte'])): vs.SetRField(m, REC, c, v)
        vs.ResetObject(m); feitos.append((fn, round(x), round(y), round(z), round(comp), round(km*comp/1000, 3)))
    return W, feitos

def planilha(nome='Lista de corte LSF', pos=None):
    """lista de corte: agrupa por funcao, perfil e comprimento, com kg/m e peso"""
    w = vs.GetObject(nome); novo = not ok(w)
    if novo: w = vs.CreateWS(nome, 4, 8)
    C = lambda l, c, t: vs.SetWSCellFormulaN(w, l, c, l, c, t)
    C(1, 1, 'LISTA DE CORTE - STEEL FRAME')
    for i, t in enumerate(('Fun\u00e7\u00e3o', 'Fabricante', 'Perfil', 'kg/m', 'Comprimento (mm)', 'Quantidade', 'Comprimento total (m)', 'Peso total (kg)')): C(2, i+1, t)
    vs.SetWSCellFormulaN(w, 3, 0, 3, 0, "=DATABASE((R IN ['%s']))" % REC)
    for i, f in enumerate(("='%s'.'Funcao'", "='%s'.'Fabricante'", "='%s'.'Perfil'", "='%s'.'kg/m'", "='%s'.'Comprimento mm'")): C(3, i+1, f % REC)
    C(3, 6, '=COUNT'); C(3, 7, "='%s'.'Comprimento mm'/1000" % REC); C(3, 8, "='%s'.'Peso kg'" % REC)
    vs.RemoveAllWSColumnOperators(w, 3, -1)
    for c in (1, 3, 5): vs.AddWSColumnOperator(w, 3, c, 1)
    for c in (7, 8): vs.AddWSColumnOperator(w, 3, c, 2)
    C(4, 1, 'TOTAL')
    for c, L in ((6, 'F'), (7, 'G'), (8, 'H')): C(4, c, '=SUM(%s3)' % L)
    for a, l in ((1, 110), (2, 95), (3, 130), (4, 50), (5, 85), (6, 75), (7, 95), (8, 80)): vs.SetWSColumnWidth(w, a, a, l)
    f = vs.GetFontID('Arial'); cor = lambda *c: vs.RGBToColorIndex(*[v*257 for v in c])
    vs.SetWSCellTextFormat(w, 1, 1, 4, 8, f, 9, 0); vs.SetWSCellTextFormat(w, 1, 1, 1, 8, f, 12, 1); vs.SetWSCellTextFormat(w, 2, 1, 2, 8, f, 9, 1); vs.SetWSCellTextFormat(w, 4, 1, 4, 8, f, 9, 1)
    vs.SetWSCellFill(w, 2, 1, 2, 8, 1, cor(205, 212, 220), 0, -1); vs.SetWSCellWrapTextFlag(w, 2, 1, 2, 8, True); vs.SetWSCellAlignment(w, 2, 4, 4, 8, 3)
    vs.SetWSCellNumberFormat(w, 3, 7, 4, 8, 2, 2, '', '')
    vs.SetWSCellOutlineBN(w, 2, 1, 4, 8, 2, 7, 255); vs.SetWSCellInsideHzBN(w, 2, 1, 4, 8, 2, 2, 255); vs.SetWSCellInsideVtBN(w, 2, 1, 4, 8, 2, 2, 255)
    vs.RecalculateWS(w)
    if pos and not ok(vs.GetWSImage(w)): vs.CreateWSImage(w, pos)
    return w
