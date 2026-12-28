@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Tesoura metalica' )
	this.SetDescription( 'Tesoura de duas aguas. Perfil: nome da biblioteca (W 150x13,0) ou medidas em mm: L 50x5, 2L 50x5, U 100x50x3, Ue 100x50x17x3, 2U, TQ 50x50x3, TC 48,3x3. Esforcos de trelica com cargas caracteristicas; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	tipo = Marionette.OIPControl( 'Tipo', Marionette.WidgetType.Popup, 0, ['Pratt', 'Howe', 'Warren com montantes'])
	vao = Marionette.OIPControl( 'Vao (m)', Marionette.WidgetType.Real, 12)
	incl = Marionette.OIPControl( 'Inclinacao (%)', Marionette.WidgetType.Real, 15)
	h0 = Marionette.OIPControl( 'Altura no apoio (mm), 0 = triangular', Marionette.WidgetType.Real, 800)
	n = Marionette.OIPControl( 'Paineis por agua', Marionette.WidgetType.Int, 5)
	pbs = Marionette.OIPControl( 'Perfil banzo superior', Marionette.WidgetType.Text, '2L 50x5')
	pbi = Marionette.OIPControl( 'Perfil banzo inferior', Marionette.WidgetType.Text, '2L 50x5')
	pmo = Marionette.OIPControl( 'Perfil montantes', Marionette.WidgetType.Text, '2L 40x4')
	pdi = Marionette.OIPControl( 'Perfil diagonais', Marionette.WidgetType.Text, '2L 40x4')
	folga = Marionette.OIPControl( 'Chapa de ligacao, perfil duplo (mm)', Marionette.WidgetType.Real, 8)
	qtd = Marionette.OIPControl( 'Quantidade de tesouras', Marionette.WidgetType.Int, 1)
	esp = Marionette.OIPControl( 'Espacamento entre tesouras (m)', Marionette.WidgetType.Real, 6)
	cota = Marionette.OIPControl( 'Altura do banzo inferior (m)', Marionette.WidgetType.Real, 0)
	cp = Marionette.OIPControl( 'Carga permanente, sem a tesoura (kN/m2)', Marionette.WidgetType.Real, 0.2)
	sc = Marionette.OIPControl( 'Sobrecarga (kN/m2)', Marionette.WidgetType.Real, 0.25)
	vento = Marionette.OIPControl( 'Succao do vento (kN/m2)', Marionette.WidgetType.Real, 0)
	legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	obj = Marionette.PortOut('hObjs')
	this.SetLinksObjects()

def RunNode(self):
	#CALCULO#
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Tesoura metalica BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	num=lambda s: float(str(s).replace('.','').replace(',','.') if ',' in str(s) else str(s) or 0)
	CL={'Banzo superior':('Tesoura-Banzos',(120,135,150)),'Banzo inferior':('Tesoura-Banzos',(120,135,150)),'Montante':('Tesoura-Montantes',(165,175,185)),'Diagonal':('Tesoura-Diagonais',(200,150,85)),'Legenda':('Tesoura-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Tesoura-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(24.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	def lib(nome):
		"perfil W da biblioteca do desenho, pelo registro do simbolo"
		if nome[:2].upper() not in('W ','HP') and not nome.upper().startswith('GERDAU'): return None
		alvo=nome.upper().replace('GERDAU','').split(' - ')[0].replace(' ','').replace('X','x'); achou=[]
		def ver(h):
			while ok(h):
				t=vs.GetTypeN(h)
				if t==92: ver(vs.FInFolder(h))
				elif t==16 and vs.GetRField(h,REC,'Fabricante')=='GERDAU':
					p=vs.GetRField(h,REC,'Perfil')
					if p.upper().replace(' ','').replace('X','x') in(alvo,alvo+',0'): achou.append(h); return
				if achou: return
				h=vs.NextObj(h)
		if ok(vs.GetObject(REC)): ver(vs.FSymDef())
		if not achou: raise ValueError('Perfil fora da biblioteca do desenho: '+nome)
		f=lambda c: num(vs.GetRField(achou[0],REC,c))
		return dict(d=f('Altura mm'),bf=f('Largura mm'),tw=f('Alma mm'),tf=f('Mesa mm'),kgm=f('kg/m'),nome=vs.GetRField(achou[0],REC,'Perfil'),fab='GERDAU')
	pa=self.Params; v_=lambda p: float(getattr(pa,p).value)
	try:
		VAO,ESP,Q=v_('vao')*1000,v_('esp')*1000,int(pa.qtd.value)
		if not 1<=Q<=100: raise ValueError('Quantidade de tesouras: use de 1 a 100')
		if not 500<=ESP<=20000: raise ValueError('Espacamento: use de 0,5 a 20 m')
		if min(v_('cp'),v_('sc'),v_('vento'),v_('folga'))<0: raise ValueError('Cargas e chapa de ligacao: use valores positivos')
		R=tesoura(VAO,v_('incl')/100,v_('h0'),int(pa.n.value),TIPOS[int(pa.tipo.value)],[secao(str(getattr(pa,p).value),v_('folga'),lib) for p in('pbs','pbi','pmo','pdi')],ESP,v_('cp'),v_('sc'),v_('vento'))
	except ValueError as e:
		texto('TESOURA: '+str(e),6000); pa.obj.value=saida; return
	Z0=v_('cota')*1000
	# ---- registro das pecas (o mesmo da biblioteca de perfis)
	CP_=[('Fabricante',4),('Familia',4),('Perfil',4),('kg/m',3),('Altura mm',3),('Largura mm',3),('Alma mm',3),('Mesa mm',3),('Area cm2',3),('Aco',4),('Origem do peso',4),('Fonte',4),('Painel',4),('Funcao',4),('Comprimento mm',1),('Peso kg',3)]
	def campos(rec,L):
		r=vs.GetObject(rec); ja=[vs.GetFldName(r,i) for i in range(1,vs.NumFields(r)+1)] if ok(r) else []
		for c,t in L:
			if c not in ja: vs.NewField(rec,c,'' if t==4 else '0',t,0)
	campos(REC,CP_)
	def solido(pol,L):
		vs.BeginXtrd(0,L*K); vs.ClosePoly(); vs.BeginPoly()
		for x,y in pol[0]: vs.AddPoint((x*K,y*K))
		vs.EndPoly(); h=vs.LNewObj()
		for f in pol[1:]:
			vs.ClosePoly(); vs.BeginPoly()
			for x,y in f: vs.AddPoint((x*K,y*K))
			vs.EndPoly(); q=vs.LNewObj(); vs.AddHole(h,q); vs.DelObject(q)
		vs.EndXtrd(); return vs.LNewObj()
	def local(x,o,dx,dz):
		"secao: x -> Y do desenho, y -> plano da tesoura; eixo (dx,0,dz)"
		c=flat(vs.Get3DCntr(x)); cx,cy,cz=c[0],c[1],c[2]; u,v,w=(0.,1.,0.),(-dz,0.,dx),(dx,0.,dz)
		al=[o[j]*K+u[j]*cx+v[j]*cy+w[j]*cz for j in range(3)]
		D=math.degrees; rx=D(math.atan2(v[2],w[2])); vs.SetRot3D(x,rx,0.,90.,cx,cy,cz)
		c=flat(vs.Get3DCntr(x)); vs.Move3DObj(x,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	etiq='T %s m'%br(VAO/1000)
	for k in range(Q):
		for fn,a,b,_,L in R['pecas']:
			s=R['S'][fn]; dx,dz=(b[0]-a[0])/L,(b[1]-a[1])/L; ext=[p for p,g_ in s['polis'] if g_>0]; furo=[p for p,g_ in s['polis'] if g_<0]
			for i,p in enumerate(ext):      # perfil duplo: dois solidos, cada um com o seu peso
				h=solido([p]+furo,L); local(h,(a[0],k*ESP,a[1]+Z0),dx,dz); vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
				m=len(ext)
				for c,t in(('Fabricante',s['fab']),('Familia','Tesoura'),('Perfil',s['nome'][1:] if m==2 else s['nome']),('kg/m',br(s['kgm']/m)),('Altura mm',br(s['ymax']-s['ymin'],1)),('Largura mm',br((s['xmax']-s['xmin']-(v_('folga') if m==2 else 0))/m,1)),('Area cm2',br(s['A']/100/m,3)),('Aco','A definir no projeto'),('Origem do peso',s['origem']),('Fonte','Biblioteca do desenho' if s['fab']=='GERDAU' else 'Medidas informadas'),('Painel',etiq),('Funcao',fn),('Comprimento mm','%d'%round(L)),('Peso kg',br(s['kgm']/m*L/1000,3))): vs.SetRField(h,REC,c,t)
				saida.append(h)
	# ---- planta: em Top/Plan o objeto mostra so o que e 2D; faixa do banzo superior e posicao dos nos
	bs=R['S']['Banzo superior']; m0,m1=bs['xmin'],bs['xmax']
	for k in range(Q):
		vs.BeginGroup(); vs.ClosePoly(); vs.BeginPoly()
		for x,y in((0,m0),(VAO,m0),(VAO,m1),(0,m1)): vs.AddPoint((x*K,(y+k*ESP)*K))
		vs.EndPoly(); L2=[vs.LNewObj()]
		for x in R['g']['X'][1:-1]:
			e=30. if abs(x-VAO/2)<1 else 0.      # cumeeira com traco maior
			vs.MoveTo((x*K,(m0-e+k*ESP)*K)); vs.LineTo((x*K,(m1+e+k*ESP)*K)); L2.append(vs.LNewObj())
		for h in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Banzos'); porclasse(h)
		vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Banzos'); saida.append(h)
	GR=R['grupos']; area=VAO*ESP/1e6; av=[]
	for k in GRUPOS:
		if k in GR and not GR[k]['ok']: av.append('%s: esbeltez %.0f'%(k,max(GR[k]['lc'],GR[k]['lt'])))
	if R['ang'][0]<30 or R['ang'][1]>60: av.append('Diagonais de %.0f a %.0f graus; usual 30 a 60'%R['ang'])
	F_=[('Tipo',4,TIPOS[int(pa.tipo.value)]),('Vao m',3,VAO/1000),('Inclinacao %',3,v_('incl')),('Altura no apoio mm',3,v_('h0')),('Altura na cumeeira mm',3,R['altura']),('Paineis por agua',1,int(pa.n.value)),('Quantidade',1,Q),('Espacamento m',3,ESP/1000),('Peso por tesoura kg',3,R['peso']),('Peso total kg',3,R['peso']*Q),('Peso kg/m2',3,R['peso']/area)]
	for k in GRUPOS:
		if k in GR: F_+=[(k,4,GR[k]['perfil']),(k+' kg/m',3,GR[k]['kgm']),(k+' compressao kN',3,GR[k]['compressao']),(k+' tracao kN',3,GR[k]['tracao']),(k+' esbeltez',3,max(GR[k]['lc'],GR[k]['lt']))]
	F_+=[('Reacao por apoio kN',3,R['reacao'][1]),('Reacao com vento kN',3,min(R['reacao_vento'][1:]) if v_('vento') else 0.),('Aviso',4,'; '.join(av) or 'Sem aviso de esbeltez ou angulo'),('Observacao',4,'Cargas caracteristicas, trelica de nos rotulados. Falta o dimensionamento (NBR 8800 ou NBR 14762) pelo responsavel tecnico')]
	campos(RT,[(a,t) for a,t,_ in F_])
	po=NIL      # a Marionete que contem as pecas
	vs.Locus((0,0)); lt=vs.LNewObj(); q=vs.GetParent(lt)
	for _ in range(8):
		if not ok(q): break
		if vs.GetTypeN(q)==86: po=q; break
		q=vs.GetParent(q)
	vs.DelObject(lt)
	if ok(po):
		if not [1 for i in range(1,vs.NumRecords(po)+1) if vs.GetName(vs.GetRecord(po,i))==RT]: vs.SetRecord(po,RT)
		for a,t,v in F_: vs.SetRField(po,RT,a,str(v) if t!=3 else br(v))
		try:
			PS='Tesoura_Metalica_BR'; pn=lambda a: a.replace('kg/m2','kg_m2').replace('kg/m','kg_m').replace('%','pct').replace(' ','_')
			if not vs.IFC_IsPsetDefined(PS):
				vs.IFC_DefPsetBegin(PS)
				for a,t,v in F_: vs.IFC_DefPsetAddMember(PS,pn(a),{4:'IfcText',3:'IfcReal',1:'IfcInteger'}[t])
				vs.IFC_DefPsetEnd(PS)
			if vs.IFC_GetIFCEntity2(po)[2]!='IfcElementAssembly': vs.IFC_SetIFCEntity(po,'IfcElementAssembly'); vs.IFC_AttachPset(po,PS)
			vs.IFC_SetEntityProp(po,'Name','Tesoura %s %s m'%(F_[0][2],br(VAO/1000))); vs.IFC_SetEntityProp(po,'ObjectType','TRUSS')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.legenda.value:
		s='TESOURA %s  %s m  i=%s%%  %s kg'%(F_[0][2].upper(),br(VAO/1000),br(v_('incl')),br(R['peso'],0))
		if Q>1: s+='  x %d = %s kg'%(Q,br(R['peso']*Q,0))
		if av: s+='\r'+'; '.join(av)
		h=texto(s,VAO*.7); vs.HMove(h,VAO*.1*K,-350*K)
	pa.obj.value=saida
