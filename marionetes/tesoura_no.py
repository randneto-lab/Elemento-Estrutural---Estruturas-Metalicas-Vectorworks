@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Tesoura metalica' )
	this.SetDescription( 'Tesoura metalica em varios formatos. Perfis nas listas dos fabricantes; o campo Outro perfil, se preenchido, vale no lugar da lista: nome do catalogo ou medidas em mm (L 50x5, U 100x50x3, Ue 100x50x17x3, TQ 50x50x3, TC 48,3x3). Esforcos de trelica com cargas caracteristicas; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	# nome interno = ordem + significado: ao mudar a ordem, o valor antigo nao cai em outro campo
	a01_formato = Marionette.OIPControl( 'Formato', Marionette.WidgetType.Popup, 0, ['Duas aguas', 'Meia agua', 'Shed', 'Banzos paralelos', 'Sem linha', 'Mansarda', 'Alpendre (preso na parede)', 'Sem tesoura (portico)'])
	a02_trelica = Marionette.OIPControl( 'Trelicamento', Marionette.WidgetType.Popup, 0, ['Pratt', 'Howe', 'Warren com montantes', 'W (Fink)', 'Asnas (pendural e escoras)'])
	a03_vao = Marionette.OIPControl( 'Vao (m)', Marionette.WidgetType.Real, 12)
	a04_inclin = Marionette.OIPControl( 'Inclinacao (%)', Marionette.WidgetType.Real, 15)
	a05_altapoio = Marionette.OIPControl( 'Altura no apoio (mm), 0 = em ponta', Marionette.WidgetType.Real, 800)
	a06_paineis = Marionette.OIPControl( 'Paineis por agua', Marionette.WidgetType.Int, 5)
	a07_shed = Marionette.OIPControl( 'Shed: posicao da cumeeira (%)', Marionette.WidgetType.Real, 85)
	a08_semlinha = Marionette.OIPControl( 'Sem linha: inclinacao do banzo inferior (%)', Marionette.WidgetType.Real, 5)
	a09_abalarg = Marionette.OIPControl( 'Mansarda: largura da aba (m)', Marionette.WidgetType.Real, 2)
	a10_abaincl = Marionette.OIPControl( 'Mansarda: inclinacao da aba (%)', Marionette.WidgetType.Real, 150)
	a11_lantlarg = Marionette.OIPControl( 'Lanternim: largura (m), 0 = sem', Marionette.WidgetType.Real, 0)
	a12_lantalt = Marionette.OIPControl( 'Lanternim: altura (m)', Marionette.WidgetType.Real, 1)
	a13_quant = Marionette.OIPControl( 'Quantidade de tesouras', Marionette.WidgetType.Int, 1)
	a14_espac = Marionette.OIPControl( 'Espacamento entre tesouras (m)', Marionette.WidgetType.Real, 6)
	a15_cota = Marionette.OIPControl( 'Altura do banzo inferior (m)', Marionette.WidgetType.Real, 0)
	b01_bsperfil = Marionette.OIPControl( 'Perfil banzo superior', Marionette.WidgetType.Popup, #PADRAO_BANZO#, #LISTA_BANZO#)
	b02_bsduplo = Marionette.OIPControl( 'Duplo banzo superior', Marionette.WidgetType.Bool, True)
	b03_bsgiro = Marionette.OIPControl( 'Giro banzo superior (graus)', Marionette.WidgetType.Popup, 0, ['0', '90', '-90', '180'])
	b04_bsoutro = Marionette.OIPControl( 'Outro perfil banzo superior', Marionette.WidgetType.Text, '')
	c01_biperfil = Marionette.OIPControl( 'Perfil banzo inferior', Marionette.WidgetType.Popup, #PADRAO_BANZO#, #LISTA_BANZO#)
	c02_biduplo = Marionette.OIPControl( 'Duplo banzo inferior', Marionette.WidgetType.Bool, True)
	c03_bigiro = Marionette.OIPControl( 'Giro banzo inferior (graus)', Marionette.WidgetType.Popup, 0, ['0', '90', '-90', '180'])
	c04_bioutro = Marionette.OIPControl( 'Outro perfil banzo inferior', Marionette.WidgetType.Text, '')
	d01_moperfil = Marionette.OIPControl( 'Perfil montantes', Marionette.WidgetType.Popup, #PADRAO_ALMA#, #LISTA_ALMA#)
	d02_moduplo = Marionette.OIPControl( 'Duplo montantes', Marionette.WidgetType.Bool, True)
	d03_mogiro = Marionette.OIPControl( 'Giro montantes (graus)', Marionette.WidgetType.Popup, 0, ['0', '90', '-90', '180'])
	d04_mooutro = Marionette.OIPControl( 'Outro perfil montantes', Marionette.WidgetType.Text, '')
	d05_apoioperfil = Marionette.OIPControl( 'Montante de apoio (pontas)', Marionette.WidgetType.Popup, 0, ['Igual aos montantes', 'Igual ao banzo superior', 'Igual ao banzo inferior', 'Outro (campo abaixo)'])
	d06_apoiooutro = Marionette.OIPControl( 'Outro perfil montante de apoio', Marionette.WidgetType.Text, '')
	d07_lantperfil = Marionette.OIPControl( 'Montante do lanternim', Marionette.WidgetType.Popup, 0, ['Igual aos montantes', 'Igual ao banzo superior', 'Igual ao banzo inferior', 'Outro (campo abaixo)'])
	d08_lantoutro = Marionette.OIPControl( 'Outro perfil montante do lanternim', Marionette.WidgetType.Text, '')
	e01_diperfil = Marionette.OIPControl( 'Perfil diagonais', Marionette.WidgetType.Popup, #PADRAO_ALMA#, #LISTA_ALMA#)
	e02_diduplo = Marionette.OIPControl( 'Duplo diagonais', Marionette.WidgetType.Bool, True)
	e03_digiro = Marionette.OIPControl( 'Giro diagonais (graus)', Marionette.WidgetType.Popup, 0, ['0', '90', '-90', '180'])
	e04_dioutro = Marionette.OIPControl( 'Outro perfil diagonais', Marionette.WidgetType.Text, '')
	f01_chapa = Marionette.OIPControl( 'Chapa de ligacao, perfil duplo (mm)', Marionette.WidgetType.Real, 8)
	g01_perm = Marionette.OIPControl( 'Carga permanente, sem a tesoura (kN/m2)', Marionette.WidgetType.Real, 0.2)
	g02_sobre = Marionette.OIPControl( 'Sobrecarga (kN/m2)', Marionette.WidgetType.Real, 0.25)
	g03_vento = Marionette.OIPControl( 'Succao do vento (kN/m2)', Marionette.WidgetType.Real, 0)
	h01_legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	entra = Marionette.PortIn([], 'Dados')
	obj = Marionette.PortOut('hObjs')
	dados = Marionette.PortOut('Dados')
	this.SetLinksObjects()

def RunNode(self):
	#CALCULO#
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Tesoura metalica BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	CL={'Banzo superior':('Tesoura-Banzos',(120,135,150)),'Banzo inferior':('Tesoura-Banzos',(120,135,150)),'Montante':('Tesoura-Montantes',(165,175,185)),'Montante de apoio':('Tesoura-Montantes',(165,175,185)),'Montante do lanternim':('Tesoura-Montantes',(165,175,185)),'Diagonal':('Tesoura-Diagonais',(200,150,85)),'Legenda':('Tesoura-Legenda',(0,0,0))}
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
	CAT=catalogo('''
#CATALOGO#
''')
	L_BANZO=#LISTA_BANZO#
	L_ALMA=#LISTA_ALMA#
	def recebe(porta):
		"dados do no anterior; None se nada estiver ligado"
		v=porta.value
		while isinstance(v,(list,tuple)): v=v[0] if v else None
		return dict(v) if isinstance(v,dict) else None
	pa=self.Params; DE=recebe(pa.entra); OV={}; SPX=[0.]; NSP=1
	if DE and not DE.get('erro') and DE['filas']>1:      # medidas do no Base e pilares valem no lugar dos campos
		OV={'a03_vao':DE['vao'],'a13_quant':DE['porticos'],'a14_espac':DE['espac'] if DE['porticos']>1 else float(pa.a14_espac.value)}; NSP=DE['filas']-1; SPX=[i*DE['vao']*1000 for i in range(NSP)]
	v_=lambda p: float(OV.get(p,getattr(pa,p).value))
	NC={'b01': 'bsperfil', 'b02': 'bsduplo', 'b03': 'bsgiro', 'b04': 'bsoutro', 'c01': 'biperfil', 'c02': 'biduplo', 'c03': 'bigiro', 'c04': 'bioutro', 'd01': 'moperfil', 'd02': 'moduplo', 'd03': 'mogiro', 'd04': 'mooutro', 'e01': 'diperfil', 'e02': 'diduplo', 'e03': 'digiro', 'e04': 'dioutro'}
	campo=lambda c: getattr(pa,c+'_'+NC[c])
	def escolha(g,lista):
		"perfil da lista ou, se preenchido, o do campo Outro perfil"
		tx=str(campo(g+'04').value or '').strip(); dup=bool(campo(g+'02').value); gi=(0,90,-90,180)[int(campo(g+'03').value)]
		if not tx:
			i=int(campo(g+'01').value); tx=lista[i if 0<=i<len(lista) else 0]
		s=do_catalogo(CAT,tx,dup,v_('f01_chapa'),gi)
		if s: return s
		if dup and tx[0]!='2' and tx[:1].upper() in('L','U'): tx='2'+tx
		return secao(tx,v_('f01_chapa'),None,gi)
	def extremo(op,outro,nome):
		"montantes das pontas: segue os montantes, um dos banzos ou um perfil proprio (com o giro dos montantes)"
		k=int(op.value); tx=str(outro.value or '').strip()
		if k<3: return PF[(2,0,1)[k]]
		if not tx: raise ValueError(nome+': escreva o perfil no campo Outro perfil')
		return do_catalogo(CAT,tx,False,v_('f01_chapa'),PF[2]['giro']) or secao(tx,v_('f01_chapa'),None,PF[2]['giro'])
	SEM=int(pa.a01_formato.value)==7
	if SEM or (DE and (DE.get('erro') or DE['filas']<2)):
		e='sem tesoura: os porticos saem no no Galpao' if SEM and not(DE and DE.get('erro')) else (DE.get('erro') or 'use 2 ou mais filas de pilares')
		if pa.h01_legenda.value: texto('TESOURA: '+e,6000)
		pa.obj.value=saida; pa.dados.value=dict(DE or {},tesoura=False) if SEM else {'erro':e}; return
	try:
		if DE and abs(DE['hult']-DE['hpilar'])>.001: raise ValueError('Pilares com alturas diferentes: use sem tesoura (portico) ou iguale as alturas')
		PF=[escolha(g,l) for g,l in(('b',L_BANZO),('c',L_BANZO),('d',L_ALMA),('e',L_ALMA))]
		VAO,ESP,Q=v_('a03_vao')*1000,v_('a14_espac')*1000,int(v_('a13_quant'))
		if not 1<=Q<=100: raise ValueError('Quantidade de tesouras: use de 1 a 100')
		if not 500<=ESP<=20000: raise ValueError('Espacamento: use de 0,5 a 20 m')
		if min(v_('g01_perm'),v_('g02_sobre'),v_('g03_vento'),v_('f01_chapa'))<0: raise ValueError('Cargas e chapa de ligacao: use valores positivos')
		R=tesoura(VAO,v_('a04_inclin')/100,v_('a05_altapoio'),int(pa.a06_paineis.value),TIPOS[int(pa.a02_trelica.value)],PF+[extremo(pa.d05_apoioperfil,pa.d06_apoiooutro,'Montante de apoio'),extremo(pa.d07_lantperfil,pa.d08_lantoutro,'Montante do lanternim')],ESP,v_('g01_perm'),v_('g02_sobre'),v_('g03_vento'),formato=FORMATOS[int(pa.a01_formato.value)],cume=v_('a07_shed')/100,incl_inf=v_('a08_semlinha')/100,aba=v_('a09_abalarg')*1000,incl_aba=v_('a10_abaincl')/100,lant=v_('a11_lantlarg')*1000,alt_lant=v_('a12_lantalt')*1000)
	except ValueError as e:
		texto('TESOURA: '+str(e),6000); pa.obj.value=saida; pa.dados.value={'erro':'corrija o no Tesoura'}; return
	# sobre pilares, a face de baixo do banzo inferior apoia na placa de topo
	Z0=v_('a15_cota')*1000 if not OV else (DE['cota']+DE['hpilar'])*1000-R['S']['Banzo inferior']['ymin']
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
	for k,XS in [(k,x) for x in SPX for k in range(Q)]:
		for fn,a,b,mk,L in R['pecas']:
			s=espelhar(R['S'][fn]) if mk==2 else R['S'][fn]; dx,dz=(b[0]-a[0])/L,(b[1]-a[1])/L; ext=[p for p,g_ in s['polis'] if g_>0]; furo=[p for p,g_ in s['polis'] if g_<0]
			for i,p in enumerate(ext):      # perfil duplo: dois solidos, cada um com o seu peso
				h=solido([p]+furo,L); local(h,(a[0]+XS,k*ESP,a[1]+Z0),dx,dz); vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
				m=len(ext); md=[s['ymax']-s['ymin'],(s['xmax']-s['xmin']-(v_('f01_chapa') if m==2 else 0))/m]
				if s['giro'] in(90,-90): md.reverse()
				for c,t in(('Fabricante',s['fab']),('Familia','Tesoura'),('Perfil',s['nome'][1:] if m==2 else s['nome']),('kg/m',br(s['kgm']/m)),('Altura mm',br(md[0],1)),('Largura mm',br(md[1],1)),('Area cm2',br(s['A']/100/m,3)),('Aco','A definir no projeto'),('Origem do peso',s['origem']),('Fonte',{'GERDAU':'Catalogo Perfis Estruturais Gerdau','ARCELORMITTAL':'Catalogos Barras e Perfis e Perfil UDC ArcelorMittal'}.get(s['fab'],'Medidas informadas')),('Painel',etiq),('Funcao',fn),('Comprimento mm','%d'%round(L)),('Peso kg',br(s['kgm']/m*L/1000,3))): vs.SetRField(h,REC,c,t)
				saida.append(h)
	# ---- planta: em Top/Plan o objeto mostra so o que e 2D; faixa do banzo superior e posicao dos nos
	bs=R['S']['Banzo superior']; m0,m1=bs['xmin'],bs['xmax']
	for k,XS in [(k,x) for x in SPX for k in range(Q)]:
		vs.BeginGroup(); vs.ClosePoly(); vs.BeginPoly()
		for x,y in((0,m0),(VAO,m0),(VAO,m1),(0,m1)): vs.AddPoint(((x+XS)*K,(y+k*ESP)*K))
		vs.EndPoly(); L2=[vs.LNewObj()]
		for x in R['g']['X'][1:-1]:
			e=30. if abs(x-R['g']['cume'])<1 else 0.      # cumeeira com traco maior
			vs.MoveTo(((x+XS)*K,(m0-e+k*ESP)*K)); vs.LineTo(((x+XS)*K,(m1+e+k*ESP)*K)); L2.append(vs.LNewObj())
		for h in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Banzos'); porclasse(h)
		vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Banzos'); saida.append(h)
	GR=R['grupos']; area=VAO*ESP/1e6; av=[]
	for k in GRUPOS:
		if k in GR and not GR[k]['ok']: av.append('%s: esbeltez %.0f'%(k,max(GR[k]['lc'],GR[k]['lt'])))
	if R['ang'][0]<30 or R['ang'][1]>60: av.append('Diagonais de %.0f a %.0f graus; usual 30 a 60'%R['ang'])
	FO=R['g']['formato']+(' com lanternim' if R['g']['lant'] else '')
	F_=[('Formato',4,FO),('Tipo',4,TIPOS[int(pa.a02_trelica.value)]),('Vao m',3,VAO/1000),('Inclinacao %',3,v_('a04_inclin')),('Altura no apoio mm',3,v_('a05_altapoio')),('Altura total mm',3,R['altura']),('Paineis por agua',1,int(pa.a06_paineis.value)),('Quantidade',1,Q*NSP),('Espacamento m',3,ESP/1000),('Peso por tesoura kg',3,R['peso']),('Peso total kg',3,R['peso']*Q*NSP),('Peso kg/m2',3,R['peso']/area)]
	for k in GRUPOS:
		if k in GR: F_+=[(k,4,GR[k]['perfil']),(k+' kg/m',3,GR[k]['kgm']),(k+' compressao kN',3,GR[k]['compressao']),(k+' tracao kN',3,GR[k]['tracao']),(k+' esbeltez',3,max(GR[k]['lc'],GR[k]['lt']))]
	F_+=[('Reacao por apoio kN',3,max(z for z,a in zip(R['reacao'],R['g']['apoios']) if a[1])),('Reacao com vento kN',3,min(z for z,a in zip(R['reacao_vento'],R['g']['apoios']) if a[1]) if v_('g03_vento') else 0.),('Reacao horizontal kN',3,max(abs(z) for z,a in zip(R['reacao'],R['g']['apoios']) if not a[1])),('Aviso',4,'; '.join(av) or 'Sem aviso de esbeltez ou angulo'),('Observacao',4,'Cargas caracteristicas, trelica de nos rotulados. Falta o dimensionamento (NBR 8800 ou NBR 14762) pelo responsavel tecnico')]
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
			vs.IFC_SetEntityProp(po,'Name','Tesoura %s %s m'%(FO,br(VAO/1000))); vs.IFC_SetEntityProp(po,'ObjectType','TRUSS')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.h01_legenda.value:
		s='TESOURA %s - %s  %s m%s  %s kg'%(FO.upper(),F_[1][2].upper(),br(VAO/1000),'' if FO=='Banzos paralelos' else '  i=%s%%'%br(v_('a04_inclin')),br(R['peso'],0))
		if Q*NSP>1: s+='  x %d = %s kg'%(Q*NSP,br(R['peso']*Q*NSP,0))
		if av: s+='\r'+'; '.join(av)
		h=texto(s,VAO*.7); vs.HMove(h,VAO*.1*K,-(350 if not OV else 1900)*K)
	pa.obj.value=saida; g=R['g']
	pa.dados.value=dict(DE or {'vao':VAO/1000,'filas':2,'porticos':Q,'espac':ESP/1000,'cota':0.,'hpilar':v_('a15_cota'),'hult':v_('a15_cota'),'meio':None},tesoura=True,formato=g['formato'],incl=g['incl'],cume=g['cume'],lant=bool(g['lant']),paineis=[k for k,x in enumerate(g['X']) if abs(x-g['cume'])<1][0] if min(abs(x-g['cume']) for x in g['X'])<1 else g['N'],X=g['X'],h0=v_('a05_altapoio'),eixo=Z0,topo=R['S']['Banzo superior']['ymax'],incl_inf=v_('a08_semlinha')/100 if g['formato']=='Sem linha' else 0.)
