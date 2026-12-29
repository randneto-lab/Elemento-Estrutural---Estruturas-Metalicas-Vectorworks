@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Galpao' )
	this.SetDescription( 'Completa o galpao: viga de portico W ou apoio sobre tesoura, tercas, correntes, maos-francesas, contraventamentos, longarinas e telhas. Usar o mesmo vao, inclinacao e espacamento da tesoura e do pilar. Quantitativo; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	a01_forma = Marionette.OIPControl( 'Telhado', Marionette.WidgetType.Popup, 0, ['Duas aguas', 'Meia agua'])
	a02_vao = Marionette.OIPControl( 'Vao (m)', Marionette.WidgetType.Real, 12)
	a03_incl = Marionette.OIPControl( 'Inclinacao (%)', Marionette.WidgetType.Real, 15)
	a04_modulos = Marionette.OIPControl( 'Quantidade de vaos no comprimento', Marionette.WidgetType.Int, 4)
	a05_espac = Marionette.OIPControl( 'Distancia entre porticos (m)', Marionette.WidgetType.Real, 6)
	a06_hpilar = Marionette.OIPControl( 'Altura do pilar (m)', Marionette.WidgetType.Real, 6)
	a07_cota = Marionette.OIPControl( 'Cota da base (m)', Marionette.WidgetType.Real, 0)
	a08_meio = Marionette.OIPControl( 'Meia largura do pilar (mm)', Marionette.WidgetType.Real, 215)
	b01_viga = Marionette.OIPControl( 'Estrutura principal', Marionette.WidgetType.Popup, 0, ['Com tesoura (outro objeto)', 'Viga de portico W'])
	b02_h0 = Marionette.OIPControl( 'Tesoura: altura no apoio (mm)', Marionette.WidgetType.Real, 800)
	b03_topo = Marionette.OIPControl( 'Tesoura: do eixo ao topo do banzo (mm)', Marionette.WidgetType.Real, 40)
	b04_vperfil = Marionette.OIPControl( 'Viga: perfil', Marionette.WidgetType.Popup, #PADRAO_VIGA#, #LISTA_VIGA#)
	b05_voutro = Marionette.OIPControl( 'Viga: outro perfil', Marionette.WidgetType.Text, '')
	b06_misula = Marionette.OIPControl( 'Viga: comprimento da misula (mm), 0 = sem', Marionette.WidgetType.Real, 1200)
	c01_tem = Marionette.OIPControl( 'Tercas', Marionette.WidgetType.Bool, True)
	c02_tperfil = Marionette.OIPControl( 'Terca: perfil', Marionette.WidgetType.Popup, #PADRAO_TERCA#, #LISTA_TERCA#)
	c03_toutro = Marionette.OIPControl( 'Terca: outro perfil', Marionette.WidgetType.Text, '')
	c04_paineis = Marionette.OIPControl( 'Tercas nos nos: paineis por agua, 0 = pela distancia', Marionette.WidgetType.Int, 5)
	c05_dmax = Marionette.OIPControl( 'Terca: distancia maxima (mm)', Marionette.WidgetType.Real, 1500)
	c06_corr = Marionette.OIPControl( 'Correntes por vao', Marionette.WidgetType.Int, 1)
	c07_cperfil = Marionette.OIPControl( 'Corrente: perfil', Marionette.WidgetType.Popup, 1, #LISTA_CONTRA#)
	d01_mao = Marionette.OIPControl( 'Maos-francesas', Marionette.WidgetType.Bool, True)
	d02_mcada = Marionette.OIPControl( 'Mao-francesa a cada quantas tercas', Marionette.WidgetType.Int, 2)
	d03_mperfil = Marionette.OIPControl( 'Mao-francesa: perfil', Marionette.WidgetType.Popup, #PADRAO_CONTRA_L#, #LISTA_CONTRA#)
	e01_xcob = Marionette.OIPControl( 'Contraventamento da cobertura', Marionette.WidgetType.Popup, 1, ['Sem', 'Vaos das pontas', 'Pontas e centro', 'Todos'])
	e02_xpain = Marionette.OIPControl( 'Cobertura: X por agua', Marionette.WidgetType.Int, 2)
	e03_xcperfil = Marionette.OIPControl( 'Cobertura: perfil', Marionette.WidgetType.Popup, 2, #LISTA_CONTRA#)
	e04_xver = Marionette.OIPControl( 'Contraventamento vertical', Marionette.WidgetType.Popup, 1, ['Sem', 'Vaos das pontas', 'Pontas e centro', 'Todos'])
	e05_xvperfil = Marionette.OIPControl( 'Vertical: perfil', Marionette.WidgetType.Popup, 3, #LISTA_CONTRA#)
	f01_longa = Marionette.OIPControl( 'Longarinas de fechamento lateral', Marionette.WidgetType.Bool, True)
	f02_lperfil = Marionette.OIPControl( 'Longarina: perfil', Marionette.WidgetType.Popup, #PADRAO_LONGA#, #LISTA_TERCA#)
	f03_ldist = Marionette.OIPControl( 'Longarina: distancia maxima (mm)', Marionette.WidgetType.Real, 1500)
	g01_telha = Marionette.OIPControl( 'Telha da cobertura', Marionette.WidgetType.Bool, False)
	g02_tlat = Marionette.OIPControl( 'Telha lateral', Marionette.WidgetType.Bool, False)
	g03_kgm2 = Marionette.OIPControl( 'Telha: peso (kg/m2)', Marionette.WidgetType.Real, 5)
	h01_legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	entra = Marionette.PortIn([], 'Dados')
	obj = Marionette.PortOut('hObjs')
	this.SetLinksObjects()

def RunNode(self):
	#CALCULO#
	#CALCULO_GALPAO#
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Galpao metalico BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	CL={'Viga de portico':('Galpao-Porticos',(70,120,185)),'Misula':('Galpao-Porticos',(70,120,185)),'Terca':('Galpao-Tercas',(165,170,175)),'Corrente':('Galpao-Correntes',(205,90,140)),'Mao-francesa':('Galpao-Maos-francesas',(40,175,180)),'Contraventamento da cobertura':('Galpao-Contraventamentos',(45,65,160)),'Contraventamento vertical':('Galpao-Contraventamentos',(45,65,160)),'Longarina de fechamento':('Galpao-Longarinas',(190,190,185)),'Telha da cobertura':('Galpao-Telhas',(120,170,215)),'Telha de fechamento':('Galpao-Telhas',(120,170,215)),'Legenda':('Galpao-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Galpao-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Galpao-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(18.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	CAT=catalogo('''
#CATALOGO#
''')
	L_VIGA=#LISTA_VIGA#
	L_TERCA=#LISTA_TERCA#
	L_CONTRA=#LISTA_CONTRA#
	def recebe(porta):
		"dados do no anterior; None se nada estiver ligado"
		v=porta.value
		while isinstance(v,(list,tuple)): v=v[0] if v else None
		return dict(v) if isinstance(v,dict) else None
	pa=self.Params; DE=recebe(pa.entra); OV={}; EX={}; NSP=1; er=''
	if DE:
		er=DE.get('erro') or ('' if DE.get('vao') else 'ligue a saida Dados da Tesoura')
		if not er:      # medidas dos nos anteriores valem no lugar dos campos
			NSP=max(1,DE['filas']-1); OV={'a02_vao':DE['vao'],'a04_modulos':max(1,DE['porticos']-1),'a05_espac':DE['espac'],'a06_hpilar':DE['hpilar'],'a07_cota':DE['cota']}; EX={'hult':DE['hult']*1000}
			if DE['meio'] is not None: OV['a08_meio']=DE['meio']
			if DE['porticos']<2: er='use 2 ou mais porticos no no Base e pilares'
			elif DE.get('tesoura'):
				if DE['formato'] in('Mansarda','Alpendre') or DE['lant']: er='tercas ainda nao acompanham mansarda, alpendre e lanternim'
				OV.update({'a01_forma':1 if DE['formato']=='Meia agua' else 0,'a03_incl':DE['incl']*100,'b01_viga':0,'b02_h0':DE['h0'],'b03_topo':DE['topo']}); EX.update(cume=DE['cume'],X=DE['X'],eixo=DE['eixo'],incl_inf=DE['incl_inf'])
			else: OV['b01_viga']=1
			if not DE.get('tesoura') and int(pa.a01_forma.value)==1 and abs(DE['hult']-DE['hpilar'])>.001: OV['a03_incl']=(DE['hult']-DE['hpilar'])/DE['vao']*100
	v_=lambda p: float(OV.get(p,getattr(pa,p).value)); n_=lambda p: int(OV.get(p,getattr(pa,p).value))
	def escolha(op,lista,outro=None):
		tx=str(outro.value or '').strip() if outro else ''
		if not tx: i=int(op.value); tx=lista[i if 0<=i<len(lista) else 0]
		return do_catalogo(CAT,tx) or secao(tx)
	try:
		if er: raise ValueError(er)
		VG=n_('b01_viga')==1; VI=escolha(pa.b04_vperfil,L_VIGA,pa.b05_voutro) if VG else None; mis=v_('b06_misula') if VG else 0.
		if VG and 'tw' not in VI: raise ValueError('Viga de portico: use perfil W ou HP da lista')
		if v_('a08_meio')<0 or v_('b03_topo')<0 or n_('d02_mcada')<1 or n_('e02_xpain')<1 or not 0<=n_('c06_corr')<=5 or not 300<=v_('c05_dmax')<=5000 or not 300<=v_('f03_ldist')<=6000: raise ValueError('Confira distancias de tercas e longarinas, correntes (0 a 5) e quantidades')
		R=dict(pecas=[],grupos={},peso=0.,area=0.)
		for sp in range(NSP):      # filas de pilares a mais: naves lado a lado
			r_=galpao(v_('a02_vao')*1000,v_('a03_incl')/100,n_('a04_modulos'),v_('a05_espac')*1000,v_('a06_hpilar')*1000,v_('b02_h0'),v_('a08_meio'),n_('a01_forma')==1,VI,mis,escolha(pa.c02_tperfil,L_TERCA,pa.c03_toutro) if pa.c01_tem.value else None,max(0,n_('c04_paineis')),v_('c05_dmax'),v_('b03_topo'),n_('c06_corr'),escolha(pa.c07_cperfil,L_CONTRA),escolha(pa.d03_mperfil,L_CONTRA) if pa.d01_mao.value else None,n_('d02_mcada'),escolha(pa.e03_xcperfil,L_CONTRA) if n_('e01_xcob') else None,VAOS_X[n_('e01_xcob')],n_('e02_xpain'),escolha(pa.e05_xvperfil,L_CONTRA) if n_('e04_xver') else None,VAOS_X[n_('e04_xver')],escolha(pa.f02_lperfil,L_TERCA) if pa.f01_longa.value else None,v_('f03_ldist'),bool(pa.g01_telha.value),bool(pa.g02_tlat.value),v_('g03_kgm2'),v_('a07_cota')*1000,lados=(sp==0,sp==NSP-1),**EX)
			for p in r_['pecas']: p['a']=(p['a'][0]+sp*v_('a02_vao')*1000,p['a'][1],p['a'][2]); R['pecas'].append(p)
			for a,g in r_['grupos'].items(): t=R['grupos'].setdefault(a,[0,0.,0.]); R['grupos'][a]=[x+y for x,y in zip(t,g)]
			R['peso']+=r_['peso']; R['area']+=r_['area']; R['comprimento']=r_['comprimento']
	except ValueError as e:
		texto('GALPAO: '+str(e),8000); pa.obj.value=saida; return
	CP_=[('Fabricante',4),('Familia',4),('Perfil',4),('kg/m',3),('Altura mm',3),('Largura mm',3),('Alma mm',3),('Mesa mm',3),('Area cm2',3),('Aco',4),('Origem do peso',4),('Fonte',4),('Painel',4),('Funcao',4),('Comprimento mm',1),('Peso kg',3)]
	def campos(rec,L):
		r=vs.GetObject(rec); ja=[vs.GetFldName(r,i) for i in range(1,vs.NumFields(r)+1)] if ok(r) else []
		for c,t in L:
			if c not in ja: vs.NewField(rec,c,'' if t==4 else '0',t,0)
	campos(REC,CP_)
	def poli(p):
		vs.ClosePoly(); vs.BeginPoly()
		for x,y in p: vs.AddPoint((x*K,y*K))
		vs.EndPoly(); return vs.LNewObj()
	def solido(pol,z0,z1):
		vs.BeginXtrd(z0*K,z1*K); h=poli(pol[0])
		for f in pol[1:]:
			q=poli(f); vs.AddHole(h,q); vs.DelObject(q)
		vs.EndXtrd(); return vs.LNewObj()
	def posicionar(h,p):
		"leva o solido criado na origem para a posicao da peca"
		u,v,w,a=p['u'],p['v'],p['w'],p['a']; c=flat(vs.Get3DCntr(h)); al=[a[j]*K+u[j]*c[0]+v[j]*c[1]+w[j]*c[2] for j in range(3)]; r=angulos(u,v,w)
		vs.SetRot3D(h,r[0],r[1],r[2],c[0],c[1],c[2]); c=flat(vs.Get3DCntr(h)); vs.Move3DObj(h,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	etiq='G %s x %s m'%(br(v_('a02_vao')),br(R['comprimento']/1000))
	FT={'GERDAU':'Catalogo Perfis Estruturais Gerdau','ARCELORMITTAL':'Catalogos Barras e Perfis e Perfil UDC ArcelorMittal'}
	for p in R['pecas']:
		s=p.get('sec'); fn=p['fn']; PL=[q for q,g in s['polis']] if s else [p['pol']]
		h=solido(PL,0,p['L']); posicionar(h,p); vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
		if s: D={'Fabricante':s['fab'],'Perfil':s['nome'],'kg/m':br(s['kgm']),'Altura mm':br(s['ymax']-s['ymin'],1),'Largura mm':br(s['xmax']-s['xmin'],1),'Area cm2':br(s['A']/100,3),'Origem do peso':s['origem'],'Fonte':FT.get(s['fab'],'Medidas informadas'),'Comprimento mm':'%d'%round(p['L'])}
		else: D={'Fabricante':'GENERICO','Perfil':p['nome'],'Origem do peso':'Calculado pelo volume, aco 7,85' if fn=='Misula' else 'Peso por m2 informado','Fonte':'Medidas informadas'}
		for c,t in dict({'Familia':'Galpao','Painel':etiq,'Funcao':fn,'Aco':'A definir no projeto','Peso kg':br(p['kg'],3)},**D).items(): vs.SetRField(h,REC,c,t)
		saida.append(h)
	# planta 2D: uma linha por peca
	vs.BeginGroup(); L2=[]
	for p in R['pecas']:
		if p['fn'] in('Telha da cobertura','Telha de fechamento','Misula','Contraventamento vertical'): continue
		a,w=p['a'],p['w']; b=[a[k]+w[k]*p['L'] for k in range(3)]
		if math.hypot(b[0]-a[0],b[1]-a[1])<1: continue
		vs.MoveTo((a[0]*K,a[1]*K)); vs.LineTo((b[0]*K,b[1]*K)); L2.append((vs.LNewObj(),CL[p['fn']][0]))
	for h,c in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,c); porclasse(h)
	vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Galpao-Tercas'); saida.append(h)
	NM=lambda fn: next((p['sec']['nome'] for p in R['pecas'] if p['fn']==fn and p.get('sec')),'Sem'); av=[]
	F_=[('Telhado',4,('Duas aguas','Meia agua')[n_('a01_forma')]),('Vao m',3,v_('a02_vao')),('Comprimento m',3,R['comprimento']/1000),('Inclinacao %',3,v_('a03_incl')),('Altura do pilar m',3,v_('a06_hpilar')),('Area em planta m2',3,R['area']),('Estrutura principal',4,'Viga de portico '+NM('Viga de portico') if VG else 'Tesoura em outro objeto'),('Peso total kg',3,R['peso']),('Peso kg/m2',3,R['peso']/R['area'])]
	for fn in('Viga de portico','Terca','Corrente','Mao-francesa','Contraventamento da cobertura','Contraventamento vertical','Longarina de fechamento'):
		g=R['grupos'].get(fn,[0,0.,0.]); F_+=[(fn,4,NM(fn)),(fn+' un',1,g[0]),(fn+' kg',3,g[2])]
	F_+=[('Observacao',4,'Nao inclui tesouras e pilares. Ligacoes nao detalhadas. Falta o dimensionamento (NBR 8800 ou NBR 14762, vento pela NBR 6123) pelo responsavel tecnico')]
	campos(RT,[(a,t) for a,t,_ in F_])
	po=NIL; vs.Locus((0,0)); lt=vs.LNewObj(); q=vs.GetParent(lt)
	for _ in range(8):
		if not ok(q): break
		if vs.GetTypeN(q)==86: po=q; break
		q=vs.GetParent(q)
	vs.DelObject(lt)
	if ok(po):
		if not [1 for i in range(1,vs.NumRecords(po)+1) if vs.GetName(vs.GetRecord(po,i))==RT]: vs.SetRecord(po,RT)
		for a,t,v in F_: vs.SetRField(po,RT,a,str(v) if t!=3 else br(v))
		try:
			PS='Galpao_Metalico_BR'; pn=lambda a: a.replace('kg/m2','kg_m2').replace('%','pct').replace(' ','_'); ent='IfcElementAssembly'
			if not vs.IFC_IsPsetDefined(PS):
				vs.IFC_DefPsetBegin(PS)
				for a,t,v in F_: vs.IFC_DefPsetAddMember(PS,pn(a),{4:'IfcText',3:'IfcReal',1:'IfcInteger'}[t])
				vs.IFC_DefPsetEnd(PS)
			if vs.IFC_GetIFCEntity2(po)[2]!=ent: vs.IFC_SetIFCEntity(po,ent)
			vs.IFC_AttachPset(po,PS); vs.IFC_SetEntityProp(po,'Name','Galpao %s x %s m'%(br(v_('a02_vao')),br(R['comprimento']/1000))); vs.IFC_SetEntityProp(po,'ObjectType','GALPAO')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.h01_legenda.value:
		s=('GALPAO %d naves de '%NSP if NSP>1 else 'GALPAO ')+'%s x %s m  i=%s%%\r%s: %s kg  (%s kg/m2)'%(br(v_('a02_vao')),br(R['comprimento']/1000),br(v_('a03_incl')),'Porticos e secundarios' if VG else 'Secundarios, sem tesouras e pilares',br(R['peso'],0),br(R['peso']/R['area'],1))
		h=texto(s,v_('a02_vao')*700); vs.HMove(h,v_('a02_vao')*100*K,-(1200 if not OV else 2900)*K)
	pa.obj.value=saida
