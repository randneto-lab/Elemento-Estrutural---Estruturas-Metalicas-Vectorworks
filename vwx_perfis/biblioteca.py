# -*- coding: utf-8 -*-
"""Biblioteca de perfis por fabricante no Vectorworks 2027: pastas, simbolos, registro unico, IFC e quantitativo.

O registro de cada simbolo e a fonte dos dados; as pecas do desenho copiam dele o kg/m e as medidas."""
import csv, math, os
import vs

P = 'StructuralMember'
REC = 'Perfil estrutural BR'
PSET = 'Perfil_Estrutural_BR'
CAMPOS = (  # nome, tipo Vectorworks (1 inteiro, 3 real, 4 texto), tipo IFC
    ('Fabricante', 4, 'IfcText'), ('Familia', 4, 'IfcText'), ('Perfil', 4, 'IfcText'), ('kg/m', 3, 'IfcReal'),
    ('Altura mm', 3, 'IfcReal'), ('Largura mm', 3, 'IfcReal'), ('Alma mm', 3, 'IfcReal'), ('Mesa mm', 3, 'IfcReal'), ('Area cm2', 3, 'IfcReal'),
    ('Aco', 4, 'IfcText'), ('Origem do peso', 4, 'IfcText'), ('Fonte', 4, 'IfcText'),
    ('Painel', 4, 'IfcText'), ('Funcao', 4, 'IfcText'), ('Comprimento mm', 1, 'IfcInteger'), ('Peso kg', 3, 'IfcReal'))
DO_PERFIL = [c[0] for c in CAMPOS[:12]]
NIL = vs.Handle(0)
ok = lambda h: bool(h) and h != NIL
num = lambda s: float(str(s).replace(',', '.') or 0)
prop = lambda n: n.replace('kg/m', 'PesoLinear_kg_m').replace(' ', '_')      # nome do campo no conjunto IFC


def br(v, c=2):
    t = '%.*f' % (c, v)
    return (t.rstrip('0').rstrip('.') if '.' in t else t).replace('.', ',')


def unidade():
    return float(vs.GetUnits()[3]) / 25.4


# ---------- registro, conjunto IFC e pastas

def registro():
    for n, t, _ in CAMPOS:
        r = vs.GetObject(REC)
        if not ok(r) or n not in [vs.GetFldName(r, i) for i in range(1, vs.NumFields(r)+1)]:
            vs.NewField(REC, n, '' if t == 4 else '0', t, 0)
    if not vs.IFC_IsPsetDefined(PSET):
        vs.IFC_DefPsetBegin(PSET)
        for n, _, t in CAMPOS:
            vs.IFC_DefPsetAddMember(PSET, prop(n), t)
        vs.IFC_DefPsetEnd(PSET)


def pasta(nome, mae=None):
    h = vs.GetObject(nome)
    if not ok(h):
        vs.NameObject(nome)
        vs.BeginFolderN(16)
        vs.EndFolder()
        h = vs.GetObject(nome)
    if mae and vs.GetParent(h) != mae:
        vs.SetParent(h, mae)
    return h


def gravar(h, dados):
    vs.SetRecord(h, REC)
    for c, v in dados.items():
        vs.SetRField(h, REC, c, v)


# ---------- simbolos

def simbolo_w(nome, d, b, tw, tf, r, k):
    """secao I com raios de concordancia, centrada"""
    if ok(vs.GetObject(nome)):
        return vs.GetObject(nome)
    y, m, a = d/2, b/2, tw/2
    pt = [(-m, y), (m, y), (m, y-tf), (a, y-tf, r), (a, tf-y, r), (m, tf-y), (m, -y), (-m, -y), (-m, tf-y), (-a, tf-y, r), (-a, y-tf, r), (-m, y-tf)]
    vs.BeginSym(nome); vs.ClosePoly(); vs.BeginPoly()
    for q in pt:
        if len(q) == 3 and q[2] > 0:
            vs.ArcTo((q[0]*k, q[1]*k), q[2]*k)
        else:
            vs.LineTo((q[0]*k, q[1]*k)) if q is not pt[0] else vs.MoveTo((q[0]*k, q[1]*k))
    vs.EndPoly(); vs.EndSym()
    return vs.GetObject(nome)


def gerdau(csv_texto):
    """cria GERDAU > Perfis W e Perfis HP"""
    k = unidade(); registro(); mae = pasta('GERDAU'); n = 0
    for r in csv.DictReader(csv_texto.splitlines(), delimiter=';'):
        fam = 'HP' if r['perfil'].startswith('HP') or '(H)' in r['perfil'] else 'W'
        sub = pasta('GERDAU - Perfis HP e W (H)' if fam == 'HP' else 'GERDAU - Perfis W', mae)
        raio = (num(r['h_mm']) - num(r['d_linha_mm'])) / 2
        nome = 'GERDAU %s - %s kg/m' % (r['perfil'], r['kg_m'])
        s = simbolo_w(nome, num(r['d_mm']), num(r['bf_mm']), num(r['tw_mm']), num(r['tf_mm']), raio, k)
        gravar(s, {'Fabricante': 'GERDAU', 'Familia': 'Pilar / estaca (abas largas)' if fam == 'HP' else 'Viga W', 'Perfil': r['perfil'], 'kg/m': r['kg_m'],
                   'Altura mm': r['d_mm'], 'Largura mm': r['bf_mm'], 'Alma mm': r['tw_mm'], 'Mesa mm': r['tf_mm'], 'Area cm2': r['area_cm2'],
                   'Aco': 'Conforme pedido', 'Origem do peso': 'Catalogo do fabricante', 'Fonte': 'Catalogo Perfis Estruturais Gerdau'})
        vs.InsertSymbolInFolder(sub, s); n += 1
    return n


def arcelormittal(csv_texto):
    """cria ARCELORMITTAL > cantoneiras, U laminado, U dobrado e U enrijecido"""
    import tesoura_calc as T
    k = unidade(); registro(); mae = pasta('ARCELORMITTAL'); n = 0
    nomes = {'Cantoneira metrica': 'Cantoneiras metricas', 'Cantoneira polegada': 'Cantoneiras polegadas', 'U laminado': 'U laminados', 'U dobrado': 'U dobrados', 'U enrijecido': 'U enrijecidos'}
    for r in csv.DictReader(csv_texto.splitlines(), delimiter=';'):
        fam = r['familia']; sub = pasta('ARCELORMITTAL - '+nomes[fam], mae); q = T.secao(r['secao']); m = [num(x) for x in r['secao'].split(' ')[1].split('x')]
        nome = 'ARCELORMITTAL %s - %s kg/m' % (r['perfil'], r['kg_m'])
        if not ok(vs.GetObject(nome)):
            vs.BeginSym(nome); vs.ClosePoly(); vs.BeginPoly()
            for x, y in q['polis'][0][0]: vs.AddPoint((x*k, y*k))
            vs.EndPoly(); vs.EndSym()
        s = vs.GetObject(nome); alma = m[2] if fam == 'U laminado' else m[-1]; mesa = m[-1]
        gravar(s, {'Fabricante': 'ARCELORMITTAL', 'Familia': fam, 'Perfil': r['perfil'], 'kg/m': r['kg_m'], 'Altura mm': br(m[0]), 'Largura mm': br(m[0] if fam[:4] == 'Cant' else m[1]),
                   'Alma mm': br(alma), 'Mesa mm': br(mesa), 'Area cm2': br(num(r['kg_m'])/.785, 2), 'Aco': 'Conforme pedido', 'Origem do peso': 'Catalogo do fabricante',
                   'Fonte': 'Catalogo Perfil UDC ArcelorMittal' if fam in ('U dobrado', 'U enrijecido') else 'Catalogo Barras e Perfis ArcelorMittal'})
        vs.InsertSymbolInFolder(sub, s); n += 1
    return n


# ---------- pecas do desenho

def perfil_da_peca(h):
    """simbolo da biblioteca que corresponde a peca, escolhida por simbolo ou pela janela Select Steel Shape"""
    n = vs.GetRField(h, P, 'ProfileSymbol') if vs.GetRField(h, P, 'MemberType') == '3' else vs.GetRField(h, P, 'ProfileSize')
    s = vs.GetObject(n) if n else NIL
    return s if ok(s) and vs.GetTypeN(s) == 16 and vs.GetRField(s, REC, 'Fabricante') else NIL


def atualizar(h, painel=None, funcao=None):
    """copia os dados do perfil, mede a peca e grava registro e IFC; devolve o peso ou None se o perfil nao e da biblioteca"""
    s = perfil_da_peca(h)
    if not ok(s):
        return None
    k = unidade()
    comp = vs.HLength(vs.GetCustomObjectPath(h)) / k
    d = {c: vs.GetRField(s, REC, c) for c in DO_PERFIL}
    peso = num(d['kg/m']) * comp / 1000
    tem = any(vs.GetName(vs.GetRecord(h, i)) == REC for i in range(1, vs.NumRecords(h)+1))
    d['Painel'] = painel if painel is not None else (vs.GetRField(h, REC, 'Painel') if tem else '')
    d['Funcao'] = funcao if funcao is not None else (vs.GetRField(h, REC, 'Funcao') if tem else '')
    d['Comprimento mm'] = str(int(round(comp))); d['Peso kg'] = br(peso, 3)
    gravar(h, d); ifc(h, d)
    return peso


LSF = {'Montante': 'STUD', 'Ombreira': 'STUD', 'Montante de verga': 'STUD', 'Guia': 'PLATE', 'Verga': 'LINTEL'}


def ifc(h, d):
    """steel frame: IfcMember. Demais: a entidade que o Vectorworks ja define para a peca (viga, pilar...)"""
    r = vs.IFC_GetIFCEntity2(h)
    ent = 'IfcMember' if d['Funcao'] in LSF else (r[3] or r[2] or 'IfcBeam')
    if r[2] != ent:
        vs.IFC_SetIFCEntity(h, ent)
    mid = vs.GetRField(h, P, 'MemberID')
    for c, v in (('Name', ' '.join(x for x in (mid, d['Funcao'], d['Perfil']) if x)), ('Description', '%s %s, %s kg/m' % (d['Fabricante'], d['Perfil'], d['kg/m'])),
                 ('ObjectType', LSF.get(d['Funcao'], d['Familia'])), ('Tag', mid)):
        vs.IFC_SetEntityProp(h, c, v)
    comum = {'IfcMember': 'Pset_MemberCommon', 'IfcBeam': 'Pset_BeamCommon', 'IfcColumn': 'Pset_ColumnCommon'}.get(ent)
    if comum:
        vs.IFC_AttachPset(h, comum); vs.IFC_SetPsetProp(h, comum, 'Reference', d['Perfil'])
    vs.IFC_AttachPset(h, 'Pset_ManufacturerTypeInformation')
    vs.IFC_SetPsetProp(h, 'Pset_ManufacturerTypeInformation', 'Manufacturer', d['Fabricante'])
    vs.IFC_SetPsetProp(h, 'Pset_ManufacturerTypeInformation', 'ModelReference', d['Perfil'])
    vs.IFC_AttachPset(h, PSET)
    for c, t, _ in CAMPOS:
        vs.IFC_SetPsetProp(h, PSET, prop(c), d[c] if t == 4 else d[c].replace(',', '.'))


def atualizar_tudo():
    """todas as pecas do desenho; devolve (atualizadas, fora da biblioteca)"""
    L = []
    vs.ForEachObject(L.append, "(T=PLUGINOBJECT) & (PON='%s')" % P)
    feitas = [atualizar(h) for h in L]
    return len([x for x in feitas if x is not None]), len([x for x in feitas if x is None])


# ---------- planilhas

def _planilha(nome, titulo, criterio, colunas, agrupar, somar, larguras, pos):
    w = vs.GetObject(nome)
    if not ok(w):
        w = vs.CreateWS(nome, 4, len(colunas))
    N = len(colunas); C = lambda l, c, t: vs.SetWSCellFormulaN(w, l, c, l, c, t)
    C(1, 1, titulo)
    vs.SetWSCellFormulaN(w, 3, 0, 3, 0, '=DATABASE((INOBJECT & %s))' % criterio)      # INOBJECT: ve tambem as pecas dentro das Marionetes
    for i, (t, f) in enumerate(colunas, 1):
        C(2, i, t); C(3, i, f)
    vs.RemoveAllWSColumnOperators(w, 3, -1)
    for c in agrupar: vs.AddWSColumnOperator(w, 3, c, 1)
    for c in somar: vs.AddWSColumnOperator(w, 3, c, 2)
    C(4, 1, 'TOTAL')
    for c, (t, f) in enumerate(colunas, 1):
        if c in somar or f == '=COUNT': C(4, c, '=SUM(%s3)' % 'ABCDEFGHIJ'[c-1])
    for i, l in enumerate(larguras, 1): vs.SetWSColumnWidth(w, i, i, l)
    f = vs.GetFontID('Arial'); cor = vs.RGBToColorIndex(205*257, 212*257, 220*257)
    for a, b, t, s in ((1, 4, 9, 0), (1, 1, 12, 1), (2, 2, 9, 1), (4, 4, 9, 1)): vs.SetWSCellTextFormat(w, a, 1, b, N, f, t, s)
    vs.SetWSCellFill(w, 2, 1, 2, N, 1, cor, 0, -1); vs.SetWSCellWrapTextFlag(w, 2, 1, 2, N, True); vs.SetWSCellAlignment(w, 2, 3, 4, N, 3)
    for c in somar: vs.SetWSCellNumberFormat(w, 3, c, 4, c, 2, 2, '', '')
    for fn, e in ((vs.SetWSCellOutlineBN, 7), (vs.SetWSCellInsideHzBN, 2), (vs.SetWSCellInsideVtBN, 2)): fn(w, 2, 1, 4, N, 2, e, 255)
    vs.RecalculateWS(w)
    if pos and not ok(vs.GetWSImage(w)): vs.CreateWSImage(w, pos)
    return w


def quantitativo(pos=None):
    R = "='%s'.'%%s'" % REC
    return _planilha('Quantitativo de perfis', 'QUANTITATIVO DE PERFIS', "(R IN ['%s'])" % REC,
                     (('Fabricante', R % 'Fabricante'), ('Perfil', R % 'Perfil'), ('kg/m', R % 'kg/m'), ('Quantidade', '=COUNT'),
                      ('Comprimento total (m)', R % 'Comprimento mm' + '/1000'), ('Peso total (kg)', R % 'Peso kg')),
                     (1, 2), (5, 6), (95, 130, 50, 75, 95, 80), pos)


def concreto(pos=None):
    """volumes e formas da fundacao, criados pelo no Base, fundacao e pilares"""
    R = "='Concreto BR'.'%s'"
    return _planilha('Quantitativo de concreto', 'QUANTITATIVO DE CONCRETO', "(R IN ['Concreto BR'])",
                     (('Elemento', R % 'Elemento'), ('Dimens\u00f5es', R % 'Dimensoes'), ('Quantidade', '=COUNT'), ('Volume (m\u00b3)', R % 'Volume m3'), ('F\u00f4rma (m\u00b2)', R % 'Forma m2')),
                     (1, 2), (4, 5), (130, 170, 75, 85, 85), pos)


def fechamentos(pos=None):
    """telhas, calhas, condutores, cumeeira e rufos do no Telhas e calhas"""
    R = "='Fechamento BR'.'%s'"
    return _planilha('Quantitativo de fechamentos', 'QUANTITATIVO DE TELHAS E CALHAS', "(R IN ['Fechamento BR'])",
                     (('Elemento', R % 'Elemento'), ('Descri\u00e7\u00e3o', R % 'Descricao'), ('Unidade', R % 'Unidade'), ('Quantidade', R % 'Quantidade'), ('\u00c1rea (m\u00b2) ou comprimento (m)', R % 'Medida'), ('Peso (kg)', R % 'Peso kg')),
                     (1, 2), (4, 5, 6), (130, 300, 55, 75, 110, 75), pos)
