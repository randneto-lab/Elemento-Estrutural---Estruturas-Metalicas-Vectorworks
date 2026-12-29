@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Base, fundacao e pilares' )
	this.SetDescription( 'Primeiro no do galpao: define vao, espacamento, quantidade e altura, e passa essas medidas pela porta Dados. Pilares, placas, chumbadores e fundacao. O campo Outro perfil, se preenchido, vale no lugar da lista. Quantitativo e esbeltez; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	a01_tipo = Marionette.OIPControl( 'Tipo de pilar', Marionette.WidgetType.Popup, 1, ['Perfil simples ou duplo', 'Trelicado (dois banzos)', 'Trelicado em caixa (quatro cantoneiras)'])
	a02_altura = Marionette.OIPControl( 'Altura do pilar (m)', Marionette.WidgetType.Real, 6)
	a03_cota = Marionette.OIPControl( 'Cota da base (m)', Marionette.WidgetType.Real, 0)
	a04_perfil = Marionette.OIPControl( 'Perfil do pilar ou dos banzos', Marionette.WidgetType.Popup, 102, ['W 610x174,0 - 174,0 kg/m (Gerdau)', 'W 610x155,0 - 155,0 kg/m (Gerdau)', 'W 610x140,0 - 140,0 kg/m (Gerdau)', 'W 610x125,0 - 125,0 kg/m (Gerdau)', 'W 610x113,0 - 113,0 kg/m (Gerdau)', 'W 610x101,0 - 101,0 kg/m (Gerdau)', 'W 530x109,0 - 109,0 kg/m (Gerdau)', 'W 530x101,0 - 101,0 kg/m (Gerdau)', 'W 530x92,0 - 92,0 kg/m (Gerdau)', 'W 530x85,0 - 85,0 kg/m (Gerdau)', 'W 530x82,0 - 82,0 kg/m (Gerdau)', 'W 530x74,0 - 74,0 kg/m (Gerdau)', 'W 530x72,0 - 72,0 kg/m (Gerdau)', 'W 530x66,0 - 66,0 kg/m (Gerdau)', 'W 460x106,0 - 106,0 kg/m (Gerdau)', 'W 460x97,0 - 97,0 kg/m (Gerdau)', 'W 460x89,0 - 89,0 kg/m (Gerdau)', 'W 460x82,0 - 82,0 kg/m (Gerdau)', 'W 460x74,0 - 74,0 kg/m (Gerdau)', 'W 460x68,0 - 68,0 kg/m (Gerdau)', 'W 460x60,0 - 60,0 kg/m (Gerdau)', 'W 460x52,0 - 52,0 kg/m (Gerdau)', 'W 410x85,0 - 85,0 kg/m (Gerdau)', 'W 410x75,0 - 75,0 kg/m (Gerdau)', 'W 410x67,0 - 67,0 kg/m (Gerdau)', 'W 410x60,0 - 60,0 kg/m (Gerdau)', 'W 410x53,0 - 53,0 kg/m (Gerdau)', 'W 410x46,1 - 46,1 kg/m (Gerdau)', 'W 410x38,8 - 38,8 kg/m (Gerdau)', 'W 360x122,0 (H) - 122,0 kg/m (Gerdau)', 'W 360x110,0 (H) - 110,0 kg/m (Gerdau)', 'W 360x101,0 (H) - 101,0 kg/m (Gerdau)', 'W 360x91,0 (H) - 91,0 kg/m (Gerdau)', 'W 360x79,0 - 79,0 kg/m (Gerdau)', 'W 360x72,0 - 72,0 kg/m (Gerdau)', 'W 360x64,0 - 64,0 kg/m (Gerdau)', 'W 360x58,0 - 58,0 kg/m (Gerdau)', 'W 360x51,0 - 51,0 kg/m (Gerdau)', 'W 360x44,6 - 44,6 kg/m (Gerdau)', 'W 360x39,0 - 39,0 kg/m (Gerdau)', 'W 360x32,9 - 32,9 kg/m (Gerdau)', 'HP 310x125,0 (H) - 125,0 kg/m (Gerdau)', 'W 310x117,0 (H) - 117,0 kg/m (Gerdau)', 'HP 310x110,0 (H) - 110,0 kg/m (Gerdau)', 'W 310x107,0 (H) - 107,0 kg/m (Gerdau)', 'W 310x97,0 (H) - 97,0 kg/m (Gerdau)', 'HP 310x93,0 (H) - 93,0 kg/m (Gerdau)', 'HP 310x79,0 (H) - 79,0 kg/m (Gerdau)', 'W 310x52,0 - 52,0 kg/m (Gerdau)', 'W 310x44,5 - 44,5 kg/m (Gerdau)', 'W 310x38,7 - 38,7 kg/m (Gerdau)', 'W 310x32,7 - 32,7 kg/m (Gerdau)', 'W 310x28,3 - 28,3 kg/m (Gerdau)', 'W 310x23,8 - 23,8 kg/m (Gerdau)', 'W 310x21,0 - 21,0 kg/m (Gerdau)', 'W 250x115,0 (H) - 115,0 kg/m (Gerdau)', 'W 250x101,0 (H) - 101,0 kg/m (Gerdau)', 'W 250x89,0 (H) - 89,0 kg/m (Gerdau)', 'HP 250x85,0 (H) - 85,0 kg/m (Gerdau)', 'W 250x80,0 (H) - 80,0 kg/m (Gerdau)', 'W 250x73,0 (H) - 73,0 kg/m (Gerdau)', 'HP 250x62,0 (H) - 62,0 kg/m (Gerdau)', 'W 250x44,8 - 44,8 kg/m (Gerdau)', 'W 250x38,5 - 38,5 kg/m (Gerdau)', 'W 250x32,7 - 32,7 kg/m (Gerdau)', 'W 250x28,4 - 28,4 kg/m (Gerdau)', 'W 250x25,3 - 25,3 kg/m (Gerdau)', 'W 250x22,3 - 22,3 kg/m (Gerdau)', 'W 250x17,9 - 17,9 kg/m (Gerdau)', 'W 200x86,0 (H) - 86,0 kg/m (Gerdau)', 'W 200x71,0 (H) - 71,0 kg/m (Gerdau)', 'W 200x59,0 (H) - 59,0 kg/m (Gerdau)', 'HP 200x53,0 (H) - 53,0 kg/m (Gerdau)', 'W 200x52,0 (H) - 52,0 kg/m (Gerdau)', 'W 200x46,1 (H) - 46,1 kg/m (Gerdau)', 'W 200x41,7 (H) - 41,7 kg/m (Gerdau)', 'W 200x35,9 (H) - 35,9 kg/m (Gerdau)', 'W 200x31,3 - 31,3 kg/m (Gerdau)', 'W 200x26,6 - 26,6 kg/m (Gerdau)', 'W 200x22,5 - 22,5 kg/m (Gerdau)', 'W 200x19,3 - 19,3 kg/m (Gerdau)', 'W 200x15,0 - 15,0 kg/m (Gerdau)', 'W 150x37,1 (H) - 37,1 kg/m (Gerdau)', 'W 150x29,8 (H) - 29,8 kg/m (Gerdau)', 'W 150x24,0 - 24,0 kg/m (Gerdau)', 'W 150x22,5 (H) - 22,5 kg/m (Gerdau)', 'W 150x18,0 - 18,0 kg/m (Gerdau)', 'W 150x13,0 - 13,0 kg/m (Gerdau)', 'U 76,2 x 6,1 - 6,1 kg/m (Arcelor)', 'U 76,2 x 7,44 - 7,44 kg/m (Arcelor)', 'U 101,6 x 8,04 - 8,04 kg/m (Arcelor)', 'U 101,6 x 9,3 - 9,3 kg/m (Arcelor)', 'U 152,4 x 12,2 - 12,2 kg/m (Arcelor)', 'U 152,4 x 15,62 - 15,62 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'U 127x50x2 - 3,43 kg/m (Arcelor)', 'U 127x50x2,65 - 4,5 kg/m (Arcelor)', 'U 127x50x3 - 5,07 kg/m (Arcelor)', 'U 150x50x2 - 3,8 kg/m (Arcelor)', 'U 150x50x2,65 - 4,97 kg/m (Arcelor)', 'U 150x50x3 - 5,6 kg/m (Arcelor)', 'U 150x60x2 - 4,12 kg/m (Arcelor)', 'U 150x60x2,65 - 5,38 kg/m (Arcelor)', 'U 150x60x3 - 6,08 kg/m (Arcelor)', 'U 200x50x2 - 4,58 kg/m (Arcelor)', 'U 200x50x2,65 - 6,02 kg/m (Arcelor)', 'U 200x50x3 - 6,78 kg/m (Arcelor)', 'U 200x75x2 - 5,37 kg/m (Arcelor)', 'U 200x75x2,65 - 7,05 kg/m (Arcelor)', 'U 200x75x3 - 7,97 kg/m (Arcelor)', 'U 300x75x2 - 6,93 kg/m (Arcelor)', 'U 300x75x2,65 - 9,13 kg/m (Arcelor)', 'U 300x75x3 - 10,32 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)', 'Ue 127x50x17x2 - 3,85 kg/m (Arcelor)', 'Ue 127x50x17x2,65 - 5 kg/m (Arcelor)', 'Ue 127x50x17x3 - 5,65 kg/m (Arcelor)', 'Ue 150x50x17x2 - 4,2 kg/m (Arcelor)', 'Ue 150x50x17x2,65 - 5,5 kg/m (Arcelor)', 'Ue 150x50x17x3 - 6,22 kg/m (Arcelor)', 'Ue 150x60x20x2 - 4,62 kg/m (Arcelor)', 'Ue 150x60x20x2,65 - 6,02 kg/m (Arcelor)', 'Ue 150x60x20x3 - 6,78 kg/m (Arcelor)', 'Ue 200x75x25x2 - 5,98 kg/m (Arcelor)', 'Ue 200x75x25x2,65 - 7,82 kg/m (Arcelor)', 'Ue 200x75x25x3 - 8,85 kg/m (Arcelor)', 'Ue 250x75x25x2 - 6,75 kg/m (Arcelor)', 'Ue 250x75x25x2,65 - 8,82 kg/m (Arcelor)', 'Ue 250x75x25x3 - 9,98 kg/m (Arcelor)', 'Ue 300x75x25x2 - 7,5 kg/m (Arcelor)', 'Ue 300x75x25x2,65 - 9,9 kg/m (Arcelor)', 'Ue 300x75x25x3 - 11,22 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)', 'L 75x7 - 7,92 kg/m (Arcelor)', 'L 75x8 - 8,95 kg/m (Arcelor)', 'L 75x9 - 10,03 kg/m (Arcelor)', 'L 75x10 - 11 kg/m (Arcelor)', 'L 90x6 - 8,3 kg/m (Arcelor)', 'L 90x7 - 9,6 kg/m (Arcelor)', 'L 90x8 - 10,9 kg/m (Arcelor)', 'L 90x9 - 12,2 kg/m (Arcelor)', 'L 90x10 - 13,4 kg/m (Arcelor)', 'L 100x6 - 9,3 kg/m (Arcelor)', 'L 100x7 - 10,7 kg/m (Arcelor)', 'L 100x8 - 12,2 kg/m (Arcelor)', 'L 100x9 - 13,49 kg/m (Arcelor)', 'L 100x10 - 15 kg/m (Arcelor)', 'L 100x12 - 17,8 kg/m (Arcelor)'])
	a05_duplo = Marionette.OIPControl( 'Duplo (perfil U ou L)', Marionette.WidgetType.Bool, False)
	a06_giro = Marionette.OIPControl( 'Giro do perfil (graus)', Marionette.WidgetType.Popup, 1, ['0', '90', '-90', '180'])
	a07_outro = Marionette.OIPControl( 'Outro perfil do pilar', Marionette.WidgetType.Text, '')
	a08_folga = Marionette.OIPControl( 'Perfil duplo: afastamento (mm)', Marionette.WidgetType.Real, 8)
	b01_largura = Marionette.OIPControl( 'Trelicado: largura no plano da tesoura (mm)', Marionette.WidgetType.Real, 400)
	b02_largura2 = Marionette.OIPControl( 'Caixa: largura no sentido longitudinal (mm)', Marionette.WidgetType.Real, 400)
	b03_passo = Marionette.OIPControl( 'Trelicado: passo (mm)', Marionette.WidgetType.Real, 500)
	b04_trelica = Marionette.OIPControl( 'Trelicado: desenho', Marionette.WidgetType.Popup, 0, ['Travessas e diagonais alternadas', 'Travessas e diagonais paralelas', 'Zigue-zague'])
	b05_tperfil = Marionette.OIPControl( 'Trelicado: perfil da trelica', Marionette.WidgetType.Popup, 1, ['L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 25,4x3,17 - 1,19 kg/m (Arcelor)', 'L 25,4x4,76 - 1,73 kg/m (Arcelor)', 'L 25,4x6,35 - 2,22 kg/m (Arcelor)', 'L 31,75x3,17 - 1,53 kg/m (Arcelor)', 'L 31,75x4,76 - 2,22 kg/m (Arcelor)', 'L 31,75x6,35 - 2,86 kg/m (Arcelor)', 'L 38,1x3,17 - 1,84 kg/m (Arcelor)', 'L 38,1x4,76 - 2,69 kg/m (Arcelor)', 'L 38,1x6,35 - 3,5 kg/m (Arcelor)', 'L 44,45x3,17 - 2,16 kg/m (Arcelor)', 'L 44,45x4,76 - 3,17 kg/m (Arcelor)', 'L 44,45x6,35 - 4,14 kg/m (Arcelor)', 'L 50,8x3,17 - 2,46 kg/m (Arcelor)', 'L 50,8x4,76 - 3,63 kg/m (Arcelor)', 'L 50,8x6,35 - 4,75 kg/m (Arcelor)', 'L 63,5x4,76 - 4,57 kg/m (Arcelor)', 'L 63,5x6,35 - 6,1 kg/m (Arcelor)', 'U 50x25x2 - 1,45 kg/m (Arcelor)', 'U 50x25x2,65 - 1,85 kg/m (Arcelor)', 'U 50x25x3 - 2,07 kg/m (Arcelor)', 'U 75x40x2 - 2,3 kg/m (Arcelor)', 'U 75x40x2,65 - 3 kg/m (Arcelor)', 'U 75x40x3 - 3,37 kg/m (Arcelor)', 'U 100x40x2 - 2,7 kg/m (Arcelor)', 'U 100x40x2,65 - 3,52 kg/m (Arcelor)', 'U 100x40x3 - 3,95 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'Ue 75x40x15x2 - 2,65 kg/m (Arcelor)', 'Ue 75x40x15x2,65 - 3,42 kg/m (Arcelor)', 'Ue 75x40x15x3 - 3,87 kg/m (Arcelor)', 'Ue 100x40x15x2 - 3,05 kg/m (Arcelor)', 'Ue 100x40x15x2,65 - 3,95 kg/m (Arcelor)', 'Ue 100x40x15x3 - 4,47 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)'])
	b06_toutro = Marionette.OIPControl( 'Trelicado: outro perfil da trelica', Marionette.WidgetType.Text, '')
	c01_base = Marionette.OIPControl( 'Placa de base: espessura (mm), 0 = sem', Marionette.WidgetType.Real, 19)
	c02_sobra = Marionette.OIPControl( 'Placa de base: sobra em volta (mm)', Marionette.WidgetType.Real, 80)
	c03_topo = Marionette.OIPControl( 'Placa de topo: espessura (mm), 0 = sem', Marionette.WidgetType.Real, 12.5)
	c04_nchumb = Marionette.OIPControl( 'Chumbadores por pilar', Marionette.WidgetType.Popup, 1, ['Sem', '4', '6', '8'])
	c05_dchumb = Marionette.OIPControl( 'Chumbador: diametro (mm)', Marionette.WidgetType.Popup, 1, ['16', '19', '22', '25', '32', '38'])
	c06_lchumb = Marionette.OIPControl( 'Chumbador: comprimento enterrado (mm)', Marionette.WidgetType.Real, 500)
	d01_filas = Marionette.OIPControl( 'Filas de pilares (no vao)', Marionette.WidgetType.Int, 2)
	d02_vao = Marionette.OIPControl( 'Distancia entre filas (m)', Marionette.WidgetType.Real, 12)
	d03_porticos = Marionette.OIPControl( 'Porticos (no comprimento)', Marionette.WidgetType.Int, 5)
	d04_espac = Marionette.OIPControl( 'Distancia entre porticos (m)', Marionette.WidgetType.Real, 6)
	d05_hult = Marionette.OIPControl( 'Altura dos pilares da ultima fila (m), 0 = igual', Marionette.WidgetType.Real, 0)
	e01_k = Marionette.OIPControl( 'Coeficiente de flambagem K no plano', Marionette.WidgetType.Real, 2)
	e02_lf = Marionette.OIPControl( 'Altura entre contencoes fora do plano (m), 0 = toda', Marionette.WidgetType.Real, 0)
	g01_fund = Marionette.OIPControl( 'Fundacao', Marionette.WidgetType.Popup, 1, ['Sem', 'Bloco ou sapata', 'Bloco sobre estacas'])
	g02_bx = Marionette.OIPControl( 'Bloco: medida no vao (mm)', Marionette.WidgetType.Real, 1200)
	g03_by = Marionette.OIPControl( 'Bloco: medida no comprimento (mm)', Marionette.WidgetType.Real, 1000)
	g04_bh = Marionette.OIPControl( 'Bloco: altura (mm)', Marionette.WidgetType.Real, 500)
	g05_arr = Marionette.OIPControl( 'Arranque: altura (mm)', Marionette.WidgetType.Real, 400)
	g06_graute = Marionette.OIPControl( 'Graute sob a placa (mm)', Marionette.WidgetType.Real, 30)
	g07_magro = Marionette.OIPControl( 'Concreto magro (mm)', Marionette.WidgetType.Real, 50)
	g08_ne = Marionette.OIPControl( 'Estacas por bloco', Marionette.WidgetType.Popup, 1, ['1', '2', '4'])
	g09_de = Marionette.OIPControl( 'Estaca: diametro (mm)', Marionette.WidgetType.Real, 300)
	g10_le = Marionette.OIPControl( 'Estaca: comprimento (m)', Marionette.WidgetType.Real, 8)
	g11_vbh = Marionette.OIPControl( 'Viga baldrame: altura (mm), 0 = sem', Marionette.WidgetType.Real, 400)
	g12_vbl = Marionette.OIPControl( 'Viga baldrame: largura (mm)', Marionette.WidgetType.Real, 200)
	f01_legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	obj = Marionette.PortOut('hObjs')
	dados = Marionette.PortOut('Dados')
	this.SetLinksObjects()

def RunNode(self):
	"""Tesouras: secoes, geometria, esforcos e esbeltez. Python puro, sem Vectorworks.
	Unidades: mm, kN, kg. Este arquivo e copiado para dentro da Marionete por ferramentas/montar_marionetes.py."""
	import math, re

	ACO = 7.85e-6      # kg/mm3
	G = 9.81e-3        # kN por kg


	def props(polis):
		"""area, centroide, inercias centrais e raio de giracao minimo de poligonos somados; (contorno, sinal)"""
		A = Sx = Sy = Ixx = Iyy = Ixy = 0.
		for p, s in polis:
			a = sx = sy = xx = yy = xy = 0.
			for i in range(len(p)):
				(x0, y0), (x1, y1) = p[i-1], p[i]
				c = x0*y1-x1*y0
				a += c/2; sx += (y0+y1)*c/6; sy += (x0+x1)*c/6
				xx += (y0*y0+y0*y1+y1*y1)*c/12; yy += (x0*x0+x0*x1+x1*x1)*c/12
				xy += (x0*y1+2*x0*y0+2*x1*y1+x1*y0)*c/24
			g = s if a > 0 else -s
			A += g*a; Sx += g*sx; Sy += g*sy; Ixx += g*xx; Iyy += g*yy; Ixy += g*xy
		cx, cy = Sy/A, Sx/A
		Ix, Iy, Ip = Ixx-A*cy*cy, Iyy-A*cx*cx, Ixy-A*cx*cy
		Imin = (Ix+Iy)/2-math.sqrt(((Ix-Iy)/2)**2+Ip*Ip)
		return dict(A=A, cx=cx, cy=cy, Ix=Ix, Iy=Iy, rmin=math.sqrt(Imin/A))


	def ret(x0, y0, x1, y1):
		return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


	def girar(p, giro):
		c, z = {0: (1, 0), 90: (0, 1), -90: (0, -1), 180: (-1, 0)}[giro]
		return [(x*c-y*z, x*z+y*c) for x, y in p]


	def secao(texto, folga=8., biblioteca=None, giro=0):
		"""interpreta o nome do perfil. biblioteca(nome) devolve dict(d, bf, tw, tf, kgm, nome, fab, area) ou None.
		x = lateral, y = no plano da tesoura; origem no centroide. giro: 0, 90, -90 ou 180 graus, em cada peca antes de montar a dupla
		(U a 90 = aberto para cima no banzo inferior e para baixo no superior, ou seja, para dentro da tesoura)"""
		t = ' '.join(texto.split(' - ')[0].replace('X', 'x').split())
		b = biblioteca(t) if biblioteca else None
		if b:
			d, m, w, f = b['d'], b['bf'], b['tw'], b['tf']
			P = [([(-m/2, -d/2), (m/2, -d/2), (m/2, f-d/2), (w/2, f-d/2), (w/2, d/2-f), (m/2, d/2-f), (m/2, d/2), (-m/2, d/2), (-m/2, d/2-f), (-w/2, d/2-f), (-w/2, f-d/2), (-m/2, f-d/2)], 1)]
			P = [(girar(x, giro), z) for x, z in P]
			return _fecha(P, b['nome'], b['fab'], b['kgm'], 'Catalogo do fabricante', giro)
		r = re.match(r'^(2L|L|2UL|UL|2U|U|2Ue|Ue|TQ|TR|TC|BR)\s*([\d.,x ]+)$', t, re.I)
		if not r:
			raise ValueError('Perfil nao reconhecido: ' + texto)
		k = r.group(1).upper()
		try:
			v = [float(z.replace(',', '.')) for z in r.group(2).replace(' ', '').split('x')]
		except ValueError:
			raise ValueError('Medidas invalidas: ' + texto)
		dup = k[0] == '2'; q = k[1:] if dup else k; g = 0.; livre = 0.
		if min(v) <= 0:
			raise ValueError('Medidas invalidas: ' + texto)
		if q == 'L':
			if len(v) == 2: v = [v[0], v[0], v[1]]
			a, c, e = _tres(v, 3, texto); cond = e < min(a, c)
			base = [(g, 0), (g+c, 0), (g+c, e), (g+e, e), (g+e, a), (g, a)]      # a = aba no plano da tesoura
			furo = None
		elif q == 'U':
			a, c, e = _tres(v, 3, texto); cond = 2*e < a and e < c
			base = [(g, 0), (g+c, 0), (g+c, e), (g+e, e), (g+e, a-e), (g+c, a-e), (g+c, a), (g, a)]; furo = None
		elif q == 'UL':      # U laminado: abas com espessura media
			a, c, e, f = _tres(v, 4, texto); cond = 2*f < a and e < c
			base = [(g, 0), (g+c, 0), (g+c, f), (g+e, f), (g+e, a-f), (g+c, a-f), (g+c, a), (g, a)]; furo = None
		elif q == 'UE':
			a, c, l, e = _tres(v, 4, texto); cond = 2*l < a and 2*e < c and e < l
			base = [(g, 0), (g+c, 0), (g+c, l), (g+c-e, l), (g+c-e, e), (g+e, e), (g+e, a-e), (g+c-e, a-e), (g+c-e, a-l), (g+c, a-l), (g+c, a), (g, a)]; furo = None
		elif q in ('TQ', 'TR'):
			if len(v) == 2: v = [v[0], v[0], v[1]]
			a, c, e = _tres(v, 3, texto); cond = 2*e < min(a, c)
			base = ret(0, 0, c, a); furo = ret(e, e, c-e, a-e)
		else:
			if q == 'BR': v = v+[v[0]/2]      # barra redonda macica
			D, e = _tres(v, 2, texto); cond = 2*e < D or q == 'BR'
			cir = lambda R: [(R*math.cos(math.pi*i/18), R*math.sin(math.pi*i/18)) for i in range(36)]
			base = cir(D/2); furo = cir(D/2-e) if q != 'BR' else None; v = v[:1] if q == 'BR' else v
		if not cond:
			raise ValueError('Espessura incompativel: ' + texto)
		if q in ('U', 'UL', 'UE') and giro == 90 and not dup: livre = a-2*v[-1]      # espaco entre as abas, onde entram montantes e diagonais
		base = girar(base, giro); furo = girar(furo, giro) if furo else None
		if dup:      # encosta cada peca na chapa de ligacao
			d = folga/2-min(x for x, y in base); base = [(x+d, y) for x, y in base]; furo = [(x+d, y) for x, y in furo] if furo else None
		P = [(base, 1)]+([(furo, -1)] if furo else [])
		if dup:
			P.append(([(-x, y) for x, y in base], 1))
		nome = '%s %s' % (r.group(1).replace('l', 'L').replace('u', 'U').replace('t', 'T').replace('q', 'Q').replace('r', 'R').replace('c', 'C').replace('b', 'B').replace('E', 'e'), 'x'.join(('%g' % z).replace('.', ',') for z in v))
		return _fecha(P, nome, 'GENERICO', None, 'Calculado pela secao, aco 7,85', giro, livre)


	def catalogo(linhas):
		"""fabricante|perfil|secao ou medidas do W|kg/m -> {nome sem espacos: dados}"""
		C = {}
		for l in linhas.strip().split('\n'):
			fab, nome, sec, k = l.strip().split('|'); C[nome.upper().replace(' ', '').replace('X', 'x')] = (fab, nome, sec, float(k.replace(',', '.')))
		return C


	def do_catalogo(C, texto, duplo=False, folga=8., giro=0):
		"""secao de um perfil de fabricante, simples ou duplo; None se nao esta no catalogo"""
		n = texto.upper().split(' - ')[0].strip()
		for f in ('GERDAU', 'ARCELORMITTAL', 'ARCELOR'): n = n.replace(f, '')
		n = n.replace(' ', '').replace('X', 'x')
		if n[:1] == '2' and n[1:2] in 'LU': duplo, n = True, n[1:]
		c = C.get(n) or C.get(n+',0')
		if not c: return None
		fab, nome, sec, k = c
		if nome[0] in 'WH':      # W e HP: sempre simples
			d, b, w, f = [float(z.replace(',', '.')) for z in sec.split('x')]
			s = secao(nome, folga, lambda t: dict(d=d, bf=b, tw=w, tf=f, kgm=k, nome=nome, fab=fab), giro); s.update(tw=w, tf=f); return s
		s = secao(('2' if duplo else '')+sec, folga, None, giro)
		s.update(nome=('2' if duplo else '')+nome, fab=fab, kgm=k*(2 if duplo else 1), origem='Catalogo do fabricante')
		return s


	def _tres(v, n, texto):
		if len(v) != n:
			raise ValueError('Numero de medidas errado: ' + texto)
		return v


	def _fecha(P, nome, fab, kgm, origem, giro=0, livre=0.):
		q = props(P); P = [([(x-q['cx'], y-q['cy']) for x, y in p], s) for p, s in P]
		pts = [z for p, s in P for z in p]
		q.update(polis=P, nome=nome, fab=fab, kgm=kgm or q['A']*ACO*1000, origem=origem, giro=giro, livre=livre,
				 ymin=min(z[1] for z in pts), ymax=max(z[1] for z in pts), xmin=min(z[0] for z in pts), xmax=max(z[0] for z in pts))
		return q


	def espelhar(s):
		"""vira a secao de cabeca para baixo (abas para cima no banzo superior)"""
		r = dict(s); r['polis'] = [([(x, -y) for x, y in p], g) for p, g in s['polis']]; r['ymin'], r['ymax'] = -s['ymax'], -s['ymin']
		return r


	TIPOS = ('Pratt', 'Howe', 'Warren com montantes', 'W (Fink)', 'Asnas (pendural e escoras)')
	FORMATOS = ('Duas aguas', 'Meia agua', 'Shed', 'Banzos paralelos', 'Sem linha', 'Mansarda', 'Alpendre')


	def geometria(vao, incl, h0, n, tipo, formato='Duas aguas', cume=.85, incl_inf=.05, aba=2000., incl_aba=1.5, lant=0., alt_lant=1000.):
		"""nos e barras. incl em fracao; h0 = altura entre eixos no apoio (0 = termina em ponta); n = paineis por agua.
		cume: posicao da cumeeira do shed; incl_inf: banzo inferior da tesoura sem linha; aba, incl_aba: mansarda; lant: largura do lanternim"""
		if formato not in FORMATOS or tipo not in TIPOS: raise ValueError('Formato ou trelicamento desconhecido')
		if not 1 <= n <= 12: raise ValueError('Paineis por agua: use de 1 a 12')
		if not 1000 <= vao <= 60000: raise ValueError('Vao: use de 1 a 60 m')
		if formato == 'Banzos paralelos': incl = 0.
		elif not .02 <= incl <= 1.5: raise ValueError('Inclinacao: use de 2 a 150 %')
		if h0 < 0 or 0 < h0 < 100: raise ValueError('Altura no apoio: 0 (ponta) ou pelo menos 100 mm')
		if formato == 'Banzos paralelos' and not h0: raise ValueError('Banzos paralelos: informe a altura no apoio')
		V = float(vao); mono = formato in ('Meia agua', 'Alpendre'); c = V if mono else V/2
		if formato == 'Shed':
			if not .55 <= cume <= .95: raise ValueError('Cumeeira do shed: use de 55 a 95 %')
			c = V*cume
		if tipo == TIPOS[4] and (n != 2 or h0 or mono): raise ValueError('Asnas: use 2 paineis por agua, altura no apoio 0 e duas aguas')
		X = [c*i/n for i in range(n+1)]
		if not mono:
			m = max(1, int(round(n*(V-c)/c))); X += [c+(V-c)*i/m for i in range(1, m+1)]
		if formato == 'Mansarda':
			if n < 2: raise ValueError('Mansarda: use pelo menos 2 paineis por agua')
			if not (.05*V <= aba <= .4*V and incl < incl_aba <= 5): raise ValueError('Mansarda: aba de 5 a 40 % do vao e mais inclinada que o telhado')
			X = [0.]+[aba+(c-aba)*i/(n-1) for i in range(n)]; X += [V-x for x in reversed(X[:-1])]
		S = len(X)-1; hc = h0+incl*c
		def topo(x):
			if formato == 'Mansarda':
				y = min(x, V-x); return h0+incl_aba*min(y, aba)+incl*max(0., y-aba)
			return h0+incl*x if x <= c+1e-6 else hc-(hc-h0)*(x-c)/(V-c)
		def base(x): return incl_inf*min(x, V-x) if formato == 'Sem linha' else 0.
		if formato == 'Sem linha' and not 0 < incl_inf <= incl-(0 if h0 else .02): raise ValueError('Sem linha: banzo inferior menos inclinado que o telhado')
		T = [topo(x) for x in X]; nos = []; B = []; ci = X.index(c) if c in X else min(range(S+1), key=lambda i: abs(X[i]-c))
		def no(x, z): nos.append((x, z)); return len(nos)-1
		ponta = lambda i: i in (0, S) and T[i]-base(X[i]) < 1.
		# nos do banzo inferior
		if tipo == TIPOS[3]:
			if S < 2: raise ValueError('W (Fink): use mais paineis')
			xi = [0.]+[X[k]+(X[k+1]-X[k])*k/(S-1.) for k in range(1, S-1)]+[V]
		elif tipo == TIPOS[4]: xi = [0., c, V]
		else: xi = X
		inf = [no(x, base(x)) for x in xi]
		sup = [(inf[0] if i == 0 else inf[-1]) if ponta(i) else no(X[i], T[i]) for i in range(S+1)]
		B += [('Banzo inferior', inf[k], inf[k+1]) for k in range(len(inf)-1)]+[('Banzo superior', sup[k], sup[k+1]) for k in range(S)]
		if tipo == TIPOS[3]:
			if not ponta(0): B += [('Montante de apoio', inf[0], sup[0]), ('Diagonal', inf[0], sup[1])]
			if not ponta(S): B += [('Montante de apoio', inf[-1], sup[S]), ('Diagonal', inf[-1], sup[S-1])]
			for k in range(1, S-1): B += [('Diagonal', inf[k], sup[k]), ('Diagonal', inf[k], sup[k+1])]
		elif tipo == TIPOS[4]:
			B += [('Montante', inf[1], sup[2]), ('Diagonal', inf[1], sup[1]), ('Diagonal', inf[1], sup[3])]
		else:
			B += [('Montante de apoio' if k in (0, S) else 'Montante', inf[k], sup[k]) for k in range(S+1) if not ponta(k)]
			for k in range(S):
				if (k == 0 and ponta(0)) or (k == S-1 and ponta(S)): continue      # painel de ponta ja e um triangulo
				e = (X[k]+X[k+1])/2 < V/2
				if formato == 'Alpendre': e = False      # em balanco, o cortante inverte
				desce = {'Pratt': e, 'Howe': not e}.get(tipo, k % 2 == 0)      # do banzo superior (k) ao inferior (k+1)
				B.append(('Diagonal', sup[k], inf[k+1]) if desce else ('Diagonal', inf[k], sup[k+1]))
		tel = [(sup[k], sup[k+1]) for k in range(S)]; cad = [sup]; lan = None
		if lant:
			if mono or formato in ('Shed', 'Banzos paralelos'): raise ValueError('Lanternim: use com cumeeira central')
			q = min(range(1, ci+1), key=lambda q: abs(X[ci+q]-X[ci-q]-lant)); a, b = ci-q, ci+q
			if a <= 0: raise ValueError('Lanternim: use mais paineis por agua')
			zl = T[a]+alt_lant; w = X[b]-X[a]; ic = incl
			if zl < T[ci]+100: raise ValueError('Lanternim: altura de pelo menos %.2f m' % ((T[ci]-T[a]+100)/1000))
			p1, p2 = no(X[a], zl), no(X[b], zl); ap = no(c, zl+ic*w/2)
			B += [('Montante do lanternim', sup[a], p1), ('Montante do lanternim', sup[b], p2), ('Diagonal', sup[ci], p1), ('Diagonal', sup[ci], p2), ('Banzo superior', p1, ap), ('Banzo superior', ap, p2)]
			tel = [t for k, t in enumerate(tel) if not a <= k < b]+[(p1, ap), (ap, p2)]; cad.append([p1, ap, p2]); lan = w
		if len(B)+3 != 2*len(nos): raise ValueError('Combinacao de formato e trelicamento sem solucao; mude os paineis')
		A = [(inf[0], 0), (inf[0], 1), (inf[-1], 1)]
		if formato == 'Alpendre': A = [(inf[-1], 0), (inf[-1], 1), (sup[-1], 0)]      # engastada na parede: apoio embaixo, tirante em cima
		return dict(nos=nos, barras=B, sup=sup, inf=inf, X=X, H=T, N=S, vao=V, incl=incl, cume=c, tel=tel, cadeias=cad, apoios=A, formato=formato, lant=lan)


	def resolver(g, F):
		"""trelica isostatica. F = {no: (Fx, Fz)} kN. Devolve normais (+ tracao) e as 3 reacoes, na ordem de g['apoios']"""
		nos, B = g['nos'], g['barras']; J = len(nos); m = len(B)
		if m+3 != 2*J: raise ValueError('Trelica nao isostatica')
		M = [[0.]*(m+4) for _ in range(2*J)]      # equilibrio dos nos: soma das normais + reacoes = -F
		for c, (_, i, j) in enumerate(B):
			dx, dz = nos[j][0]-nos[i][0], nos[j][1]-nos[i][1]; L = math.hypot(dx, dz)
			for a, s in ((i, 1), (j, -1)): M[2*a][c] = s*dx/L; M[2*a+1][c] = s*dz/L
		for k, (a, d) in enumerate(g['apoios']): M[2*a+d][m+k] = 1.
		for a, (fx, fz) in F.items(): M[2*a][-1] -= fx; M[2*a+1][-1] -= fz
		n = 2*J
		for c in range(n):
			p = max(range(c, n), key=lambda r: abs(M[r][c]))
			if abs(M[p][c]) < 1e-9: raise ValueError('Trelica instavel; mude os paineis ou as alturas')
			M[c], M[p] = M[p], M[c]
			for r in range(c+1, n):
				f = M[r][c]/M[c][c]
				if f:
					for k in range(c, n+1): M[r][k] -= f*M[c][k]
		x = [0.]*n
		for r in range(n-1, -1, -1): x[r] = (M[r][n]-sum(M[r][k]*x[k] for k in range(r+1, n)))/M[r][r]
		return x[:m], x[m:]


	def cargas(g, q, esp, normal=False):
		"""q em kN/m2 nos nos do telhado. normal=False: vertical para baixo, por area em planta. True: succao, normal ao telhado, para fora"""
		F = {}; e = esp/1000.
		for i, j in g['tel']:
			a, b = g['nos'][i], g['nos'][j]; dx, dz = (b[0]-a[0])/1000., (b[1]-a[1])/1000.
			f = (-q*e*dz, q*e*dx) if normal else (0., -q*e*dx)
			for k in (i, j): u = F.get(k, (0., 0.)); F[k] = (u[0]+f[0]/2, u[1]+f[1]/2)
		return F


	def somar(*L):
		F = {}
		for D in L:
			for k, (a, b) in D.items(): u = F.get(k, (0., 0.)); F[k] = (u[0]+a, u[1]+b)
		return F


	GRUPOS = ('Banzo superior', 'Banzo inferior', 'Montante', 'Diagonal', 'Montante de apoio', 'Montante do lanternim')


	def tesoura(vao, incl, h0, n, tipo, perfis, esp, cp, sc, vento, **forma):
		"""perfis = secoes (banzo superior, banzo inferior, montantes, diagonais e, se diferentes dos montantes, apoio e lanternim).
		Peca: (funcao, inicio, fim, marca, comprimento); marca 1 = banzo, 2 = secao espelhada (abertura do U para o meio do vao). Devolve geometria, pecas e resumo por grupo"""
		g = geometria(vao, incl, h0, n, tipo, **forma); S = dict(zip(GRUPOS, list(perfis)+[perfis[2]]*(6-len(perfis)))); nos = g['nos']; pecas = []
		ss = S['Banzo superior'] = espelhar(S['Banzo superior']); si = S['Banzo inferior']; corda = {}
		def cadeia(L, fn, face):
			"uma peca por trecho reto; guarda a direcao do banzo em cada no"
			U = []
			for a, b in zip(L, L[1:]):
				d = math.hypot(nos[b][0]-nos[a][0], nos[b][1]-nos[a][1]); U.append(((nos[b][0]-nos[a][0])/d, (nos[b][1]-nos[a][1])/d))
			ini = 0
			for k in range(1, len(U)+1):
				if k == len(U) or abs(U[k][0]*U[ini][1]-U[k][1]*U[ini][0]) > 1e-6: pecas.append((fn, nos[L[ini]], nos[L[k]], 1)); ini = k
			for k, v in enumerate(L):
				u = [U[z] for z in (k-1, k) if 0 <= z < len(U)]; x, y = sum(z[0] for z in u), sum(z[1] for z in u); d = math.hypot(x, y)
				corda.setdefault(v, ((x/d, y/d), face))
		cadeia(g['inf'], 'Banzo inferior', (si['livre'], max(0., si['ymax'])))
		for L in g['cadeias']: cadeia(L, 'Banzo superior', (ss['livre'], max(0., -ss['ymin'])))
		for fn, i, j in g['barras']:
			if fn[:5] == 'Banzo': continue
			if nos[i][1] > nos[j][1]: i, j = j, i      # de baixo para cima
			a, b = nos[i], nos[j]; L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L); r = []
			for v in (i, j): d, (li, f) = corda[v]; f = 0. if S[fn]['xmax']-S[fn]['xmin'] <= li else f; r.append(f/max(abs(u[0]*d[1]-u[1]*d[0]), .2))      # ate a face do banzo, ou ate o eixo se cabe dentro do U deitado
			if sum(r) > .6*L: r = [z*.6*L/sum(r) for z in r]
			pecas.append((fn, (a[0]+u[0]*r[0], a[1]+u[1]*r[0]), (b[0]-u[0]*r[1], b[1]-u[1]*r[1]), 2 if len(fn) > 8 and a[0] < g['cume']-1 else 0))
		comp = lambda p: math.hypot(p[2][0]-p[1][0], p[2][1]-p[1][1])
		peso = sum(comp(p)*S[p[0]]['kgm']/1000 for p in pecas)
		pp = peso*G/(g['vao']/1000*esp/1000)                                              # peso proprio por m2 em planta
		N1, R1 = resolver(g, cargas(g, cp+pp+sc, esp))
		N2, R2 = resolver(g, somar(cargas(g, cp+pp, esp), cargas(g, vento, esp, True))) if vento else (N1, R1)
		R = {}
		for k in GRUPOS:
			I = [i for i, b in enumerate(g['barras']) if b[0] == k]
			if not I: continue
			T = [x for i in I for x in (N1[i], N2[i])]
			lam = [(math.hypot(nos[b[2]][0]-nos[b[1]][0], nos[b[2]][1]-nos[b[1]][1])/S[k]['rmin'], min(N1[i], N2[i]) < -.01) for i, b in ((i, g['barras'][i]) for i in I)]
			lc = max([l for l, x in lam if x] or [0.]); lt = max([l for l, x in lam if not x] or [0.])
			R[k] = dict(perfil=S[k]['nome'], kgm=S[k]['kgm'], n=len([p for p in pecas if p[0] == k]), comp=sum(comp(p) for p in pecas if p[0] == k),
						peso=sum(comp(p) for p in pecas if p[0] == k)*S[k]['kgm']/1000, tracao=max(0., max(T)), compressao=max(0., -min(T)), lc=lc, lt=lt, ok=lc <= 200 and lt <= 300)
		ang = [math.degrees(math.atan2(abs(nos[j][1]-nos[i][1]), abs(nos[j][0]-nos[i][0]))) for f, i, j in g['barras'] if f == 'Diagonal']
		return dict(g=g, S=S, pecas=[p+(comp(p),) for p in pecas], peso=peso, grupos=R, altura=max(z for x, z in nos)-min(z for x, z in nos), reacao=R1, reacao_vento=R2, ang=(min(ang), max(ang)) if ang else (0., 0.), N=(N1, N2))
	"""Pilar metalico: perfil simples ou duplo, trelicado de dois banzos ou caixa de quatro cantoneiras. Python puro.
	Usa as secoes de tesoura_calc (props, girar, espelhar, ACO). Eixos: X = plano da tesoura, Y = longitudinal, Z = altura; mm."""
	TIPOS_P = ('Perfil simples ou duplo', 'Trelicado (dois banzos)', 'Trelicado em caixa (quatro cantoneiras)')
	TRELICA_P = ('Travessas e diagonais alternadas', 'Travessas e diagonais paralelas', 'Zigue-zague')


	def em_planta(s):
		"""poligonos da secao em (X, Y) do desenho: a altura do perfil fica no plano da tesoura"""
		return [([(-y, x) for x, y in p], g) for p, g in s['polis']]


	def caixa(P):
		z = [q for p, g in P for q in p]; return min(x for x, y in z), min(y for x, y in z), max(x for x, y in z), max(y for x, y in z)


	def pilar(tipo, H, s, t=None, b=400., b2=400., passo=400., trelica='Zigue-zague', base=0., topo=0., sobra=80., K=2., Lf=0.):
		"""s = secao do pilar, dos banzos ou da cantoneira; t = secao da trelica. base e topo = espessura das placas (0 = sem).
		Peca: dict(fn, pol [(x, y)...] com sinal, ini, fim, u) ; u = eixo x da secao no espaco"""
		if not 1000 <= H <= 30000: raise ValueError('Altura: use de 1 a 30 m')
		z0, z1 = float(base), float(H-topo); L = z1-z0; pecas = []; bars = []
		if tipo == TIPOS_P[0]: P = [(em_planta(s), 0., 0.)]
		else:
			if not 100 <= b <= 3000 or not 100 <= b2 <= 3000: raise ValueError('Largura do trelicado: use de 100 a 3000 mm')
			if not 100 <= passo <= L: raise ValueError('Passo da trelica: de 100 mm ate a altura do pilar')
			if tipo == TIPOS_P[1]:
				e = em_planta(espelhar(s)); d = em_planta(s)      # giro 90: U aberto para dentro nos dois lados
				P = [(e, -b/2, 0.), (d, b/2, 0.)]; faces = [((-b/2, 0.), (b/2, 0.))]
			else:
				if s['nome'][:1] != 'L': raise ValueError('Pilar em caixa: use cantoneira simples (L)')
				c = [(x+0., y+0.) for x, y in s['polis'][0][0]]
				P = [([([(sx*y, sy*x) for x, y in c], 1)], -sx*b/2, -sy*b2/2) for sx in (1, -1) for sy in (1, -1)]
				q = [(-b/2, -b2/2), (b/2, -b2/2), (b/2, b2/2), (-b/2, b2/2)]; faces = [(q[k], q[(k+1) % 4]) for k in range(4)]
			n = max(2, int(round(L/passo))); h = L/n; lim = max(t['ymax']-t['ymin'], 20.)/2+5
			for (ax, ay), (cx, cy) in faces:
				la = math.hypot(cx-ax, cy-ay); dx, dy = (cx-ax)/la, (cy-ay)/la; N = (-dy, dx, 0.)
				# recuo ate a face do banzo, medido na direcao da face
				def face(px, py, s_):
					pol = [m for m in P if abs(m[1]-px) < 1e-6 and abs(m[2]-py) < 1e-6][0][0]
					r = max(s_*(x*dx+y*dy) for p_, g_ in pol for x, y in p_); return max(0., r)
				ra, rc = face(ax, ay, 1.), face(cx, cy, -1.)
				if s['livre'] and t['xmax']-t['xmin'] <= s['livre'] and tipo == TIPOS_P[1]: ra = rc = 0.
				if ra+rc > .7*la: raise ValueError('Trelicado: banzos encostados; aumente a largura')
				def barra(za, zc):
					pecas_b.append(((ax+dx*ra, ay+dy*ra, za+(zc-za)*ra/la), (cx-dx*rc, cy-dy*rc, zc-(zc-za)*rc/la), N))
				pecas_b = []
				barra(z0+lim, z0+lim); barra(z1-lim, z1-lim)
				for k in range(n):
					a, d = z0+k*h, z0+(k+1)*h
					if k == 0: a += lim
					if k == n-1: d -= lim
					if k and trelica != TRELICA_P[2]: barra(z0+k*h, z0+k*h)
					barra(*((a, d) if k % 2 == 0 or trelica == TRELICA_P[1] else (d, a)))
				bars += pecas_b
		for pol, x, y in P: pecas.append(dict(fn='Pilar' if tipo == TIPOS_P[0] else 'Banzo do pilar', tipo='v', pol=pol, x=x, y=y, z0=z0, z1=z1, comp=L, sec=s))
		for a, c, N in bars: pecas.append(dict(fn='Trelica do pilar', tipo='b', a=a, c=c, N=N, comp=math.sqrt(sum((c[i]-a[i])**2 for i in range(3))), sec=t))
		# secao composta: inercia em torno dos dois eixos (sem a deformacao por cortante da trelica)
		T = [([(x+px, y+py) for x, y in p], g) for pol, px, py in P for p, g in pol]; q = props(T); cx = caixa(T)
		rx, ry = math.sqrt(q['Iy']/q['A']), math.sqrt(q['Ix']/q['A'])      # rx: flexao no plano da tesoura
		lam = [K*H/rx, (Lf or H)/ry]
		if t: lam.append(passo/s['rmin'])
		placas = []
		if base: placas.append(('Placa de base', cx[0]-sobra, cx[1]-sobra, cx[2]+sobra, cx[3]+sobra, 0., base))
		if topo: placas.append(('Placa de topo', cx[0]-15, cx[1]-15, cx[2]+15, cx[3]+15, H-topo, H))
		kp = lambda p: (p[3]-p[1])*(p[4]-p[2])*(p[6]-p[5])*ACO
		peso = sum(p['sec']['kgm']*p['comp']/1000 for p in pecas)+sum(kp(p) for p in placas)
		return dict(pecas=pecas, placas=[p+(kp(p),) for p in placas], peso=peso, caixa=cx, secao=T, A=q['A'], rx=rx, ry=ry, lam=lam, kgm=sum(p['sec']['kgm'] for p in pecas if p['tipo'] == 'v'))


	def chumbadores(cx, sobra, n):
		"""posicoes (x, y) de 4, 6 ou 8 chumbadores, no meio da sobra da placa"""
		x0, x1, y0, y1 = cx[0]-sobra/2, cx[2]+sobra/2, cx[1]-sobra/2, cx[3]+sobra/2; m = n//2
		if x1-x0 >= y1-y0: return [(x0+(x1-x0)*k/(m-1), y) for k in range(m) for y in (y0, y1)]
		return [(x, y0+(y1-y0)*k/(m-1)) for k in range(m) for x in (x0, x1)]


	FUND = ('Sem', 'Bloco ou sapata', 'Bloco sobre estacas')


	def fundacao(tipo, cx, sobra, bx, by, hb, hp, graute, magro, ne, de, le):
		"""volumes de concreto de um pilar, com z = 0 na face de baixo da placa: [(nome, x0, y0, x1, y1, z0, z1)] e estacas [(x, y, z0, z1)]"""
		if tipo == FUND[0]: return [], []
		f = 50.; a = (cx[0]-sobra-f, cx[1]-sobra-f, cx[2]+sobra+f, cx[3]+sobra+f); xc, yc = (cx[0]+cx[2])/2, (cx[1]+cx[3])/2
		if min(hb, graute+1, magro+1) <= 0 or hp < 0: raise ValueError('Fundacao: confira as alturas')
		E = []
		if tipo == FUND[2]:
			if not 150 <= de <= 1500 or not 1 <= le/1000. <= 60: raise ValueError('Estaca: diametro de 150 a 1500 mm e comprimento de 1 a 60 m')
			d = 3*de; P = {1: [(0, 0)], 2: [(-d/2, 0), (d/2, 0)], 4: [(-d/2, -d/2), (d/2, -d/2), (d/2, d/2), (-d/2, d/2)]}[ne]
			m = de/2+150; bx = max(bx, max(p[0] for p in P)*2+2*m); by = max(by, max(p[1] for p in P)*2+2*m)
		bx, by = max(bx, a[2]-a[0]), max(by, a[3]-a[1]); z = -graute; V = []
		if hp: V.append(('Arranque', a[0], a[1], a[2], a[3], z-hp, z))
		b = (xc-bx/2, yc-by/2, xc+bx/2, yc+by/2); V.append(('Bloco sobre estacas' if E or tipo == FUND[2] else 'Bloco ou sapata', b[0], b[1], b[2], b[3], z-hp-hb, z-hp))
		if magro: V.append(('Concreto magro', b[0]-50, b[1]-50, b[2]+50, b[3]+50, z-hp-hb-magro, z-hp-hb))
		if tipo == FUND[2]: E = [(xc+x, yc+y, z-hp-hb+50-le, z-hp-hb+50) for x, y in P]
		return V, E
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Pilar metalico BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	CL={'Pilar':('Pilar-Perfis',(120,135,150)),'Banzo do pilar':('Pilar-Perfis',(120,135,150)),'Trelica do pilar':('Pilar-Trelica',(200,150,85)),'Placa de base':('Pilar-Placas',(150,160,170)),'Placa de topo':('Pilar-Placas',(150,160,170)),'Chumbador':('Pilar-Chumbadores',(90,90,90)),'Concreto':('Fundacao-Concreto',(200,200,195)),'Concreto magro':('Fundacao-Concreto magro',(225,222,210)),'Estaca':('Fundacao-Estacas',(180,175,165)),'Legenda':('Pilar-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Pilar-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Pilar-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(18.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	CAT=catalogo('''
ARCELORMITTAL|L 40x3|L 40x3|1,84
ARCELORMITTAL|L 40x4|L 40x4|2,42
ARCELORMITTAL|L 40x5|L 40x5|2,97
ARCELORMITTAL|L 45x3|L 45x3|2,09
ARCELORMITTAL|L 45x4|L 45x4|2,74
ARCELORMITTAL|L 45x5|L 45x5|3,38
ARCELORMITTAL|L 45x6|L 45x6|4,07
ARCELORMITTAL|L 50x3|L 50x3|2,33
ARCELORMITTAL|L 50x4|L 50x4|3,06
ARCELORMITTAL|L 50x5|L 50x5|3,77
ARCELORMITTAL|L 50x6|L 50x6|4,47
ARCELORMITTAL|L 60x4|L 60x4|3,7
ARCELORMITTAL|L 60x5|L 60x5|4,57
ARCELORMITTAL|L 60x6|L 60x6|5,42
ARCELORMITTAL|L 65x4|L 65x4|4,03
ARCELORMITTAL|L 65x5|L 65x5|4,98
ARCELORMITTAL|L 65x6|L 65x6|5,91
ARCELORMITTAL|L 75x5|L 75x5|5,71
ARCELORMITTAL|L 75x6|L 75x6|6,87
ARCELORMITTAL|L 75x7|L 75x7|7,92
ARCELORMITTAL|L 75x8|L 75x8|8,95
ARCELORMITTAL|L 75x9|L 75x9|10,03
ARCELORMITTAL|L 75x10|L 75x10|11
ARCELORMITTAL|L 90x6|L 90x6|8,3
ARCELORMITTAL|L 90x7|L 90x7|9,6
ARCELORMITTAL|L 90x8|L 90x8|10,9
ARCELORMITTAL|L 90x9|L 90x9|12,2
ARCELORMITTAL|L 90x10|L 90x10|13,4
ARCELORMITTAL|L 100x6|L 100x6|9,3
ARCELORMITTAL|L 100x7|L 100x7|10,7
ARCELORMITTAL|L 100x8|L 100x8|12,2
ARCELORMITTAL|L 100x9|L 100x9|13,49
ARCELORMITTAL|L 100x10|L 100x10|15
ARCELORMITTAL|L 100x12|L 100x12|17,8
ARCELORMITTAL|L 12,7x3,17|L 12,7x3,17|0,55
ARCELORMITTAL|L 15,87x2,5|L 15,87x2,5|0,57
ARCELORMITTAL|L 15,87x3,17|L 15,87x3,17|0,71
ARCELORMITTAL|L 19,05x2,5|L 19,05x2,5|0,7
ARCELORMITTAL|L 19,05x3,17|L 19,05x3,17|0,87
ARCELORMITTAL|L 22,22x3,17|L 22,22x3,17|1,04
ARCELORMITTAL|L 25,4x3,17|L 25,4x3,17|1,19
ARCELORMITTAL|L 25,4x4,76|L 25,4x4,76|1,73
ARCELORMITTAL|L 25,4x6,35|L 25,4x6,35|2,22
ARCELORMITTAL|L 31,75x3,17|L 31,75x3,17|1,53
ARCELORMITTAL|L 31,75x4,76|L 31,75x4,76|2,22
ARCELORMITTAL|L 31,75x6,35|L 31,75x6,35|2,86
ARCELORMITTAL|L 38,1x3,17|L 38,1x3,17|1,84
ARCELORMITTAL|L 38,1x4,76|L 38,1x4,76|2,69
ARCELORMITTAL|L 38,1x6,35|L 38,1x6,35|3,5
ARCELORMITTAL|L 44,45x3,17|L 44,45x3,17|2,16
ARCELORMITTAL|L 44,45x4,76|L 44,45x4,76|3,17
ARCELORMITTAL|L 44,45x6,35|L 44,45x6,35|4,14
ARCELORMITTAL|L 50,8x3,17|L 50,8x3,17|2,46
ARCELORMITTAL|L 50,8x4,76|L 50,8x4,76|3,63
ARCELORMITTAL|L 50,8x6,35|L 50,8x6,35|4,75
ARCELORMITTAL|L 50,8x7,94|L 50,8x7,94|5,83
ARCELORMITTAL|L 50,8x9,53|L 50,8x9,53|6,99
ARCELORMITTAL|L 63,5x4,76|L 63,5x4,76|4,57
ARCELORMITTAL|L 63,5x6,35|L 63,5x6,35|6,1
ARCELORMITTAL|L 63,5x7,94|L 63,5x7,94|7,45
ARCELORMITTAL|L 63,5x9,53|L 63,5x9,53|8,78
ARCELORMITTAL|L 76,2x4,76|L 76,2x4,76|5,52
ARCELORMITTAL|L 76,2x6,35|L 76,2x6,35|7,29
ARCELORMITTAL|L 76,2x7,94|L 76,2x7,94|9,07
ARCELORMITTAL|L 76,2x9,53|L 76,2x9,53|10,71
ARCELORMITTAL|L 76,2x12,7|L 76,2x12,7|14
ARCELORMITTAL|L 88,9x6,35|L 88,9x6,35|8,62
ARCELORMITTAL|L 88,9x7,94|L 88,9x7,94|10,71
ARCELORMITTAL|L 88,9x9,53|L 88,9x9,53|12,65
ARCELORMITTAL|L 101,6x6,35|L 101,6x6,35|9,82
ARCELORMITTAL|L 101,6x7,94|L 101,6x7,94|12,23
ARCELORMITTAL|L 101,6x9,53|L 101,6x9,53|14,58
ARCELORMITTAL|L 101,6x12,7|L 101,6x12,7|19,05
ARCELORMITTAL|L 101,6x15,87|L 101,6x15,87|23,36
ARCELORMITTAL|L 127x7,94|L 127x7,94|15,33
ARCELORMITTAL|L 127x9,53|L 127x9,53|18,31
ARCELORMITTAL|L 127x12,7|L 127x12,7|24,11
ARCELORMITTAL|U 76,2 x 6,1|UL 76,2x35,81x4,32x7,11|6,1
ARCELORMITTAL|U 76,2 x 7,44|UL 76,2x38,05x6,55x7,12|7,44
ARCELORMITTAL|U 101,6 x 8,04|UL 101,6x40,23x4,57x7,85|8,04
ARCELORMITTAL|U 101,6 x 9,3|UL 101,6x41,83x6,27x7,7|9,3
ARCELORMITTAL|U 152,4 x 12,2|UL 152,4x48,77x5,08x8,93|12,2
ARCELORMITTAL|U 152,4 x 15,62|UL 152,4x51,66x7,98x8,86|15,62
ARCELORMITTAL|U 45x17x2|U 45x17x2|1,11
ARCELORMITTAL|U 45x17x2,25|U 45x17x2,25|1,24
ARCELORMITTAL|U 45x17x2,65|U 45x17x2,65|1,42
ARCELORMITTAL|U 45x17x3|U 45x17x3|1,58
ARCELORMITTAL|U 50x25x2|U 50x25x2|1,45
ARCELORMITTAL|U 50x25x2,25|U 50x25x2,25|1,61
ARCELORMITTAL|U 50x25x2,65|U 50x25x2,65|1,85
ARCELORMITTAL|U 50x25x3|U 50x25x3|2,07
ARCELORMITTAL|U 68x30x2|U 68x30x2|1,88
ARCELORMITTAL|U 68x30x2,25|U 68x30x2,25|2,1
ARCELORMITTAL|U 68x30x2,65|U 68x30x2,65|2,43
ARCELORMITTAL|U 68x30x3|U 68x30x3|2,73
ARCELORMITTAL|U 75x40x2|U 75x40x2|2,3
ARCELORMITTAL|U 75x40x2,25|U 75x40x2,25|2,58
ARCELORMITTAL|U 75x40x2,65|U 75x40x2,65|3
ARCELORMITTAL|U 75x40x3|U 75x40x3|3,37
ARCELORMITTAL|U 92x30x2|U 92x30x2|2,27
ARCELORMITTAL|U 92x30x2,25|U 92x30x2,25|2,53
ARCELORMITTAL|U 92x30x2,65|U 92x30x2,65|2,93
ARCELORMITTAL|U 92x30x3|U 92x30x3|3,3
ARCELORMITTAL|U 98x25x2|U 98x25x2|2,2
ARCELORMITTAL|U 98x25x2,25|U 98x25x2,25|2,45
ARCELORMITTAL|U 98x25x2,65|U 98x25x2,65|2,85
ARCELORMITTAL|U 98x25x3|U 98x25x3|3,2
ARCELORMITTAL|U 100x40x2|U 100x40x2|2,7
ARCELORMITTAL|U 100x40x2,25|U 100x40x2,25|3,02
ARCELORMITTAL|U 100x40x2,65|U 100x40x2,65|3,52
ARCELORMITTAL|U 100x40x3|U 100x40x3|3,95
ARCELORMITTAL|U 100x50x2|U 100x50x2|3,02
ARCELORMITTAL|U 100x50x2,25|U 100x50x2,25|3,37
ARCELORMITTAL|U 100x50x2,65|U 100x50x2,65|3,93
ARCELORMITTAL|U 100x50x3|U 100x50x3|4,43
ARCELORMITTAL|U 120x30x2|U 120x30x2|2,7
ARCELORMITTAL|U 120x30x2,25|U 120x30x2,25|3,02
ARCELORMITTAL|U 120x30x2,65|U 120x30x2,65|3,52
ARCELORMITTAL|U 120x30x3|U 120x30x3|3,95
ARCELORMITTAL|U 120x40x2|U 120x40x2|3,02
ARCELORMITTAL|U 120x40x2,25|U 120x40x2,25|3,37
ARCELORMITTAL|U 120x40x2,65|U 120x40x2,65|3,93
ARCELORMITTAL|U 120x40x3|U 120x40x3|4,43
ARCELORMITTAL|U 127x50x2|U 127x50x2|3,43
ARCELORMITTAL|U 127x50x2,25|U 127x50x2,25|3,85
ARCELORMITTAL|U 127x50x2,65|U 127x50x2,65|4,5
ARCELORMITTAL|U 127x50x3|U 127x50x3|5,07
ARCELORMITTAL|U 150x50x2|U 150x50x2|3,8
ARCELORMITTAL|U 150x50x2,25|U 150x50x2,25|4,25
ARCELORMITTAL|U 150x50x2,65|U 150x50x2,65|4,97
ARCELORMITTAL|U 150x50x3|U 150x50x3|5,6
ARCELORMITTAL|U 150x60x2|U 150x60x2|4,12
ARCELORMITTAL|U 150x60x2,25|U 150x60x2,25|4,62
ARCELORMITTAL|U 150x60x2,65|U 150x60x2,65|5,38
ARCELORMITTAL|U 150x60x3|U 150x60x3|6,08
ARCELORMITTAL|U 200x50x2|U 200x50x2|4,58
ARCELORMITTAL|U 200x50x2,25|U 200x50x2,25|5,13
ARCELORMITTAL|U 200x50x2,65|U 200x50x2,65|6,02
ARCELORMITTAL|U 200x50x3|U 200x50x3|6,78
ARCELORMITTAL|U 200x75x2|U 200x75x2|5,37
ARCELORMITTAL|U 200x75x2,25|U 200x75x2,25|6,02
ARCELORMITTAL|U 200x75x2,65|U 200x75x2,65|7,05
ARCELORMITTAL|U 200x75x3|U 200x75x3|7,97
ARCELORMITTAL|U 300x75x2|U 300x75x2|6,93
ARCELORMITTAL|U 300x75x2,25|U 300x75x2,25|7,78
ARCELORMITTAL|U 300x75x2,65|U 300x75x2,65|9,13
ARCELORMITTAL|U 300x75x3|U 300x75x3|10,32
ARCELORMITTAL|Ue 50x25x10x2|Ue 50x25x10x2|1,63
ARCELORMITTAL|Ue 50x25x10x2,25|Ue 50x25x10x2,25|1,8
ARCELORMITTAL|Ue 50x25x10x2,65|Ue 50x25x10x2,65|2,12
ARCELORMITTAL|Ue 50x25x10x3|Ue 50x25x10x3|2,4
ARCELORMITTAL|Ue 70x40x17x2|Ue 70x40x17x2|2,57
ARCELORMITTAL|Ue 70x40x17x2,25|Ue 70x40x17x2,25|2,92
ARCELORMITTAL|Ue 70x40x17x2,65|Ue 70x40x17x2,65|3,3
ARCELORMITTAL|Ue 70x40x17x3|Ue 70x40x17x3|3,7
ARCELORMITTAL|Ue 75x25x15x2|Ue 75x25x15x2|2,18
ARCELORMITTAL|Ue 75x25x15x2,25|Ue 75x25x15x2,25|2,42
ARCELORMITTAL|Ue 75x25x15x2,65|Ue 75x25x15x2,65|2,78
ARCELORMITTAL|Ue 75x25x15x3|Ue 75x25x15x3|3,15
ARCELORMITTAL|Ue 75x40x15x2|Ue 75x40x15x2|2,65
ARCELORMITTAL|Ue 75x40x15x2,25|Ue 75x40x15x2,25|2,95
ARCELORMITTAL|Ue 75x40x15x2,65|Ue 75x40x15x2,65|3,42
ARCELORMITTAL|Ue 75x40x15x3|Ue 75x40x15x3|3,87
ARCELORMITTAL|Ue 90x60x20x2|Ue 90x60x20x2|3,67
ARCELORMITTAL|Ue 90x60x20x2,25|Ue 90x60x20x2,25|4,1
ARCELORMITTAL|Ue 90x60x20x2,65|Ue 90x60x20x2,65|4,77
ARCELORMITTAL|Ue 90x60x20x3|Ue 90x60x20x3|5,32
ARCELORMITTAL|Ue 100x40x15x2|Ue 100x40x15x2|3,05
ARCELORMITTAL|Ue 100x40x15x2,25|Ue 100x40x15x2,25|3,38
ARCELORMITTAL|Ue 100x40x15x2,65|Ue 100x40x15x2,65|3,95
ARCELORMITTAL|Ue 100x40x15x3|Ue 100x40x15x3|4,47
ARCELORMITTAL|Ue 100x50x17x2|Ue 100x50x17x2|3,42
ARCELORMITTAL|Ue 100x50x17x2,25|Ue 100x50x17x2,25|3,82
ARCELORMITTAL|Ue 100x50x17x2,65|Ue 100x50x17x2,65|4,45
ARCELORMITTAL|Ue 100x50x17x3|Ue 100x50x17x3|5,03
ARCELORMITTAL|Ue 127x25x15x2|Ue 127x25x15x2|3
ARCELORMITTAL|Ue 127x25x15x2,25|Ue 127x25x15x2,25|3,33
ARCELORMITTAL|Ue 127x25x15x2,65|Ue 127x25x15x2,65|3,87
ARCELORMITTAL|Ue 127x25x15x3|Ue 127x25x15x3|4,38
ARCELORMITTAL|Ue 127x50x17x2|Ue 127x50x17x2|3,85
ARCELORMITTAL|Ue 127x50x17x2,25|Ue 127x50x17x2,25|4,3
ARCELORMITTAL|Ue 127x50x17x2,65|Ue 127x50x17x2,65|5
ARCELORMITTAL|Ue 127x50x17x3|Ue 127x50x17x3|5,65
ARCELORMITTAL|Ue 150x50x17x2|Ue 150x50x17x2|4,2
ARCELORMITTAL|Ue 150x50x17x2,25|Ue 150x50x17x2,25|4,7
ARCELORMITTAL|Ue 150x50x17x2,65|Ue 150x50x17x2,65|5,5
ARCELORMITTAL|Ue 150x50x17x3|Ue 150x50x17x3|6,22
ARCELORMITTAL|Ue 150x60x20x2|Ue 150x60x20x2|4,62
ARCELORMITTAL|Ue 150x60x20x2,25|Ue 150x60x20x2,25|5,15
ARCELORMITTAL|Ue 150x60x20x2,65|Ue 150x60x20x2,65|6,02
ARCELORMITTAL|Ue 150x60x20x3|Ue 150x60x20x3|6,78
ARCELORMITTAL|Ue 200x75x25x2|Ue 200x75x25x2|5,98
ARCELORMITTAL|Ue 200x75x25x2,25|Ue 200x75x25x2,25|6,72
ARCELORMITTAL|Ue 200x75x25x2,65|Ue 200x75x25x2,65|7,82
ARCELORMITTAL|Ue 200x75x25x3|Ue 200x75x25x3|8,85
ARCELORMITTAL|Ue 210x30x15x2|Ue 210x30x15x2|4,47
ARCELORMITTAL|Ue 210x30x15x2,25|Ue 210x30x15x2,25|4,98
ARCELORMITTAL|Ue 210x30x15x2,65|Ue 210x30x15x2,65|5,8
ARCELORMITTAL|Ue 210x30x15x3|Ue 210x30x15x3|6,5
ARCELORMITTAL|Ue 250x75x25x2|Ue 250x75x25x2|6,75
ARCELORMITTAL|Ue 250x75x25x2,25|Ue 250x75x25x2,25|7,6
ARCELORMITTAL|Ue 250x75x25x2,65|Ue 250x75x25x2,65|8,82
ARCELORMITTAL|Ue 250x75x25x3|Ue 250x75x25x3|9,98
ARCELORMITTAL|Ue 300x75x25x2|Ue 300x75x25x2|7,5
ARCELORMITTAL|Ue 300x75x25x2,25|Ue 300x75x25x2,25|8,45
ARCELORMITTAL|Ue 300x75x25x2,65|Ue 300x75x25x2,65|9,9
ARCELORMITTAL|Ue 300x75x25x3|Ue 300x75x25x3|11,22
GERDAU|W 610x174,0|616x325x14,0x21,6|174,0
GERDAU|W 610x155,0|611x324x12,7x19,0|155,0
GERDAU|W 610x140,0|617x230x13,1x22,2|140,0
GERDAU|W 610x125,0|612x229x11,9x19,6|125,0
GERDAU|W 610x113,0|608x228x11,2x17,3|113,0
GERDAU|W 610x101,0|603x228x10,5x14,9|101,0
GERDAU|W 530x109,0|539x211x11,6x18,8|109,0
GERDAU|W 530x101,0|537x210x10,9x17,4|101,0
GERDAU|W 530x92,0|533x209x10,2x15,6|92,0
GERDAU|W 530x85,0|535x166x10,3x16,5|85,0
GERDAU|W 530x82,0|528x209x9,5x13,3|82,0
GERDAU|W 530x74,0|529x166x9,7x13,6|74,0
GERDAU|W 530x72,0|524x207x9,0x10,9|72,0
GERDAU|W 530x66,0|525x165x8,9x11,4|66,0
GERDAU|W 460x106,0|469x194x12,6x20,6|106,0
GERDAU|W 460x97,0|466x193x11,4x19,0|97,0
GERDAU|W 460x89,0|463x192x10,5x17,7|89,0
GERDAU|W 460x82,0|460x191x9,9x16,0|82,0
GERDAU|W 460x74,0|457x190x9,0x14,5|74,0
GERDAU|W 460x68,0|459x154x9,1x15,4|68,0
GERDAU|W 460x60,0|455x153x8,0x13,3|60,0
GERDAU|W 460x52,0|450x152x7,6x10,8|52,0
GERDAU|W 410x85,0|417x181x10,9x18,2|85,0
GERDAU|W 410x75,0|413x180x9,7x16,0|75,0
GERDAU|W 410x67,0|410x179x8,8x14,4|67,0
GERDAU|W 410x60,0|407x178x7,7x12,8|60,0
GERDAU|W 410x53,0|403x177x7,5x10,9|53,0
GERDAU|W 410x46,1|403x140x7,0x11,2|46,1
GERDAU|W 410x38,8|399x140x6,4x8,8|38,8
GERDAU|W 360x122,0 (H)|363x257x13,0x21,7|122,0
GERDAU|W 360x110,0 (H)|360x256x11,4x19,9|110,0
GERDAU|W 360x101,0 (H)|357x255x10,5x18,3|101,0
GERDAU|W 360x91,0 (H)|353x254x9,5x16,4|91,0
GERDAU|W 360x79,0|354x205x9,4x16,8|79,0
GERDAU|W 360x72,0|350x204x8,6x15,1|72,0
GERDAU|W 360x64,0|347x203x7,7x13,5|64,0
GERDAU|W 360x58,0|358x172x7,9x13,1|58,0
GERDAU|W 360x51,0|355x171x7,2x11,6|51,0
GERDAU|W 360x44,6|352x171x6,9x9,8|44,6
GERDAU|W 360x39,0|353x128x6,5x10,7|39,0
GERDAU|W 360x32,9|349x127x5,8x8,5|32,9
GERDAU|HP 310x125,0 (H)|312x312x17,4x17,4|125,0
GERDAU|W 310x117,0 (H)|314x307x11,9x18,7|117,0
GERDAU|HP 310x110,0 (H)|308x310x15,4x15,5|110,0
GERDAU|W 310x107,0 (H)|311x306x10,9x17,0|107,0
GERDAU|W 310x97,0 (H)|308x305x9,9x15,4|97,0
GERDAU|HP 310x93,0 (H)|303x308x13,1x13,1|93,0
GERDAU|HP 310x79,0 (H)|299x306x11,0x11,0|79,0
GERDAU|W 310x52,0|317x167x7,6x13,2|52,0
GERDAU|W 310x44,5|313x166x6,6x11,2|44,5
GERDAU|W 310x38,7|310x165x5,8x9,7|38,7
GERDAU|W 310x32,7|313x102x6,6x10,8|32,7
GERDAU|W 310x28,3|309x102x6,0x8,9|28,3
GERDAU|W 310x23,8|305x101x5,6x6,7|23,8
GERDAU|W 310x21,0|303x101x5,1x5,7|21,0
GERDAU|W 250x115,0 (H)|269x259x13,5x22,1|115,0
GERDAU|W 250x101,0 (H)|264x257x11,9x19,6|101,0
GERDAU|W 250x89,0 (H)|260x256x10,7x17,3|89,0
GERDAU|HP 250x85,0 (H)|254x260x14,4x14,4|85,0
GERDAU|W 250x80,0 (H)|256x255x9,4x15,6|80,0
GERDAU|W 250x73,0 (H)|253x254x8,6x14,2|73,0
GERDAU|HP 250x62,0 (H)|246x256x10,5x10,7|62,0
GERDAU|W 250x44,8|266x148x7,6x13,0|44,8
GERDAU|W 250x38,5|262x147x6,6x11,2|38,5
GERDAU|W 250x32,7|258x146x6,1x9,1|32,7
GERDAU|W 250x28,4|260x102x6,4x10,0|28,4
GERDAU|W 250x25,3|257x102x6,1x8,4|25,3
GERDAU|W 250x22,3|254x102x5,8x6,9|22,3
GERDAU|W 250x17,9|251x101x4,8x5,3|17,9
GERDAU|W 200x86,0 (H)|222x209x13,0x20,6|86,0
GERDAU|W 200x71,0 (H)|216x206x10,2x17,4|71,0
GERDAU|W 200x59,0 (H)|210x205x9,1x14,2|59,0
GERDAU|HP 200x53,0 (H)|204x207x11,3x11,3|53,0
GERDAU|W 200x52,0 (H)|206x204x7,9x12,6|52,0
GERDAU|W 200x46,1 (H)|203x203x7,2x11,0|46,1
GERDAU|W 200x41,7 (H)|205x166x7,2x11,8|41,7
GERDAU|W 200x35,9 (H)|201x165x6,2x10,2|35,9
GERDAU|W 200x31,3|210x134x6,4x10,2|31,3
GERDAU|W 200x26,6|207x133x5,8x8,4|26,6
GERDAU|W 200x22,5|206x102x6,2x8,0|22,5
GERDAU|W 200x19,3|203x102x5,8x6,5|19,3
GERDAU|W 200x15,0|200x100x4,3x5,2|15,0
GERDAU|W 150x37,1 (H)|162x154x8,1x11,6|37,1
GERDAU|W 150x29,8 (H)|157x153x6,6x9,3|29,8
GERDAU|W 150x24,0|160x102x6,6x10,3|24,0
GERDAU|W 150x22,5 (H)|152x152x5,8x6,6|22,5
GERDAU|W 150x18,0|153x102x5,8x7,1|18,0
GERDAU|W 150x13,0|148x100x4,3x4,9|13,0
''')
	L_PILAR=['W 610x174,0 - 174,0 kg/m (Gerdau)', 'W 610x155,0 - 155,0 kg/m (Gerdau)', 'W 610x140,0 - 140,0 kg/m (Gerdau)', 'W 610x125,0 - 125,0 kg/m (Gerdau)', 'W 610x113,0 - 113,0 kg/m (Gerdau)', 'W 610x101,0 - 101,0 kg/m (Gerdau)', 'W 530x109,0 - 109,0 kg/m (Gerdau)', 'W 530x101,0 - 101,0 kg/m (Gerdau)', 'W 530x92,0 - 92,0 kg/m (Gerdau)', 'W 530x85,0 - 85,0 kg/m (Gerdau)', 'W 530x82,0 - 82,0 kg/m (Gerdau)', 'W 530x74,0 - 74,0 kg/m (Gerdau)', 'W 530x72,0 - 72,0 kg/m (Gerdau)', 'W 530x66,0 - 66,0 kg/m (Gerdau)', 'W 460x106,0 - 106,0 kg/m (Gerdau)', 'W 460x97,0 - 97,0 kg/m (Gerdau)', 'W 460x89,0 - 89,0 kg/m (Gerdau)', 'W 460x82,0 - 82,0 kg/m (Gerdau)', 'W 460x74,0 - 74,0 kg/m (Gerdau)', 'W 460x68,0 - 68,0 kg/m (Gerdau)', 'W 460x60,0 - 60,0 kg/m (Gerdau)', 'W 460x52,0 - 52,0 kg/m (Gerdau)', 'W 410x85,0 - 85,0 kg/m (Gerdau)', 'W 410x75,0 - 75,0 kg/m (Gerdau)', 'W 410x67,0 - 67,0 kg/m (Gerdau)', 'W 410x60,0 - 60,0 kg/m (Gerdau)', 'W 410x53,0 - 53,0 kg/m (Gerdau)', 'W 410x46,1 - 46,1 kg/m (Gerdau)', 'W 410x38,8 - 38,8 kg/m (Gerdau)', 'W 360x122,0 (H) - 122,0 kg/m (Gerdau)', 'W 360x110,0 (H) - 110,0 kg/m (Gerdau)', 'W 360x101,0 (H) - 101,0 kg/m (Gerdau)', 'W 360x91,0 (H) - 91,0 kg/m (Gerdau)', 'W 360x79,0 - 79,0 kg/m (Gerdau)', 'W 360x72,0 - 72,0 kg/m (Gerdau)', 'W 360x64,0 - 64,0 kg/m (Gerdau)', 'W 360x58,0 - 58,0 kg/m (Gerdau)', 'W 360x51,0 - 51,0 kg/m (Gerdau)', 'W 360x44,6 - 44,6 kg/m (Gerdau)', 'W 360x39,0 - 39,0 kg/m (Gerdau)', 'W 360x32,9 - 32,9 kg/m (Gerdau)', 'HP 310x125,0 (H) - 125,0 kg/m (Gerdau)', 'W 310x117,0 (H) - 117,0 kg/m (Gerdau)', 'HP 310x110,0 (H) - 110,0 kg/m (Gerdau)', 'W 310x107,0 (H) - 107,0 kg/m (Gerdau)', 'W 310x97,0 (H) - 97,0 kg/m (Gerdau)', 'HP 310x93,0 (H) - 93,0 kg/m (Gerdau)', 'HP 310x79,0 (H) - 79,0 kg/m (Gerdau)', 'W 310x52,0 - 52,0 kg/m (Gerdau)', 'W 310x44,5 - 44,5 kg/m (Gerdau)', 'W 310x38,7 - 38,7 kg/m (Gerdau)', 'W 310x32,7 - 32,7 kg/m (Gerdau)', 'W 310x28,3 - 28,3 kg/m (Gerdau)', 'W 310x23,8 - 23,8 kg/m (Gerdau)', 'W 310x21,0 - 21,0 kg/m (Gerdau)', 'W 250x115,0 (H) - 115,0 kg/m (Gerdau)', 'W 250x101,0 (H) - 101,0 kg/m (Gerdau)', 'W 250x89,0 (H) - 89,0 kg/m (Gerdau)', 'HP 250x85,0 (H) - 85,0 kg/m (Gerdau)', 'W 250x80,0 (H) - 80,0 kg/m (Gerdau)', 'W 250x73,0 (H) - 73,0 kg/m (Gerdau)', 'HP 250x62,0 (H) - 62,0 kg/m (Gerdau)', 'W 250x44,8 - 44,8 kg/m (Gerdau)', 'W 250x38,5 - 38,5 kg/m (Gerdau)', 'W 250x32,7 - 32,7 kg/m (Gerdau)', 'W 250x28,4 - 28,4 kg/m (Gerdau)', 'W 250x25,3 - 25,3 kg/m (Gerdau)', 'W 250x22,3 - 22,3 kg/m (Gerdau)', 'W 250x17,9 - 17,9 kg/m (Gerdau)', 'W 200x86,0 (H) - 86,0 kg/m (Gerdau)', 'W 200x71,0 (H) - 71,0 kg/m (Gerdau)', 'W 200x59,0 (H) - 59,0 kg/m (Gerdau)', 'HP 200x53,0 (H) - 53,0 kg/m (Gerdau)', 'W 200x52,0 (H) - 52,0 kg/m (Gerdau)', 'W 200x46,1 (H) - 46,1 kg/m (Gerdau)', 'W 200x41,7 (H) - 41,7 kg/m (Gerdau)', 'W 200x35,9 (H) - 35,9 kg/m (Gerdau)', 'W 200x31,3 - 31,3 kg/m (Gerdau)', 'W 200x26,6 - 26,6 kg/m (Gerdau)', 'W 200x22,5 - 22,5 kg/m (Gerdau)', 'W 200x19,3 - 19,3 kg/m (Gerdau)', 'W 200x15,0 - 15,0 kg/m (Gerdau)', 'W 150x37,1 (H) - 37,1 kg/m (Gerdau)', 'W 150x29,8 (H) - 29,8 kg/m (Gerdau)', 'W 150x24,0 - 24,0 kg/m (Gerdau)', 'W 150x22,5 (H) - 22,5 kg/m (Gerdau)', 'W 150x18,0 - 18,0 kg/m (Gerdau)', 'W 150x13,0 - 13,0 kg/m (Gerdau)', 'U 76,2 x 6,1 - 6,1 kg/m (Arcelor)', 'U 76,2 x 7,44 - 7,44 kg/m (Arcelor)', 'U 101,6 x 8,04 - 8,04 kg/m (Arcelor)', 'U 101,6 x 9,3 - 9,3 kg/m (Arcelor)', 'U 152,4 x 12,2 - 12,2 kg/m (Arcelor)', 'U 152,4 x 15,62 - 15,62 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'U 127x50x2 - 3,43 kg/m (Arcelor)', 'U 127x50x2,65 - 4,5 kg/m (Arcelor)', 'U 127x50x3 - 5,07 kg/m (Arcelor)', 'U 150x50x2 - 3,8 kg/m (Arcelor)', 'U 150x50x2,65 - 4,97 kg/m (Arcelor)', 'U 150x50x3 - 5,6 kg/m (Arcelor)', 'U 150x60x2 - 4,12 kg/m (Arcelor)', 'U 150x60x2,65 - 5,38 kg/m (Arcelor)', 'U 150x60x3 - 6,08 kg/m (Arcelor)', 'U 200x50x2 - 4,58 kg/m (Arcelor)', 'U 200x50x2,65 - 6,02 kg/m (Arcelor)', 'U 200x50x3 - 6,78 kg/m (Arcelor)', 'U 200x75x2 - 5,37 kg/m (Arcelor)', 'U 200x75x2,65 - 7,05 kg/m (Arcelor)', 'U 200x75x3 - 7,97 kg/m (Arcelor)', 'U 300x75x2 - 6,93 kg/m (Arcelor)', 'U 300x75x2,65 - 9,13 kg/m (Arcelor)', 'U 300x75x3 - 10,32 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)', 'Ue 127x50x17x2 - 3,85 kg/m (Arcelor)', 'Ue 127x50x17x2,65 - 5 kg/m (Arcelor)', 'Ue 127x50x17x3 - 5,65 kg/m (Arcelor)', 'Ue 150x50x17x2 - 4,2 kg/m (Arcelor)', 'Ue 150x50x17x2,65 - 5,5 kg/m (Arcelor)', 'Ue 150x50x17x3 - 6,22 kg/m (Arcelor)', 'Ue 150x60x20x2 - 4,62 kg/m (Arcelor)', 'Ue 150x60x20x2,65 - 6,02 kg/m (Arcelor)', 'Ue 150x60x20x3 - 6,78 kg/m (Arcelor)', 'Ue 200x75x25x2 - 5,98 kg/m (Arcelor)', 'Ue 200x75x25x2,65 - 7,82 kg/m (Arcelor)', 'Ue 200x75x25x3 - 8,85 kg/m (Arcelor)', 'Ue 250x75x25x2 - 6,75 kg/m (Arcelor)', 'Ue 250x75x25x2,65 - 8,82 kg/m (Arcelor)', 'Ue 250x75x25x3 - 9,98 kg/m (Arcelor)', 'Ue 300x75x25x2 - 7,5 kg/m (Arcelor)', 'Ue 300x75x25x2,65 - 9,9 kg/m (Arcelor)', 'Ue 300x75x25x3 - 11,22 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)', 'L 75x7 - 7,92 kg/m (Arcelor)', 'L 75x8 - 8,95 kg/m (Arcelor)', 'L 75x9 - 10,03 kg/m (Arcelor)', 'L 75x10 - 11 kg/m (Arcelor)', 'L 90x6 - 8,3 kg/m (Arcelor)', 'L 90x7 - 9,6 kg/m (Arcelor)', 'L 90x8 - 10,9 kg/m (Arcelor)', 'L 90x9 - 12,2 kg/m (Arcelor)', 'L 90x10 - 13,4 kg/m (Arcelor)', 'L 100x6 - 9,3 kg/m (Arcelor)', 'L 100x7 - 10,7 kg/m (Arcelor)', 'L 100x8 - 12,2 kg/m (Arcelor)', 'L 100x9 - 13,49 kg/m (Arcelor)', 'L 100x10 - 15 kg/m (Arcelor)', 'L 100x12 - 17,8 kg/m (Arcelor)']
	L_ALMA=['L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 25,4x3,17 - 1,19 kg/m (Arcelor)', 'L 25,4x4,76 - 1,73 kg/m (Arcelor)', 'L 25,4x6,35 - 2,22 kg/m (Arcelor)', 'L 31,75x3,17 - 1,53 kg/m (Arcelor)', 'L 31,75x4,76 - 2,22 kg/m (Arcelor)', 'L 31,75x6,35 - 2,86 kg/m (Arcelor)', 'L 38,1x3,17 - 1,84 kg/m (Arcelor)', 'L 38,1x4,76 - 2,69 kg/m (Arcelor)', 'L 38,1x6,35 - 3,5 kg/m (Arcelor)', 'L 44,45x3,17 - 2,16 kg/m (Arcelor)', 'L 44,45x4,76 - 3,17 kg/m (Arcelor)', 'L 44,45x6,35 - 4,14 kg/m (Arcelor)', 'L 50,8x3,17 - 2,46 kg/m (Arcelor)', 'L 50,8x4,76 - 3,63 kg/m (Arcelor)', 'L 50,8x6,35 - 4,75 kg/m (Arcelor)', 'L 63,5x4,76 - 4,57 kg/m (Arcelor)', 'L 63,5x6,35 - 6,1 kg/m (Arcelor)', 'U 50x25x2 - 1,45 kg/m (Arcelor)', 'U 50x25x2,65 - 1,85 kg/m (Arcelor)', 'U 50x25x3 - 2,07 kg/m (Arcelor)', 'U 75x40x2 - 2,3 kg/m (Arcelor)', 'U 75x40x2,65 - 3 kg/m (Arcelor)', 'U 75x40x3 - 3,37 kg/m (Arcelor)', 'U 100x40x2 - 2,7 kg/m (Arcelor)', 'U 100x40x2,65 - 3,52 kg/m (Arcelor)', 'U 100x40x3 - 3,95 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'Ue 75x40x15x2 - 2,65 kg/m (Arcelor)', 'Ue 75x40x15x2,65 - 3,42 kg/m (Arcelor)', 'Ue 75x40x15x3 - 3,87 kg/m (Arcelor)', 'Ue 100x40x15x2 - 3,05 kg/m (Arcelor)', 'Ue 100x40x15x2,65 - 3,95 kg/m (Arcelor)', 'Ue 100x40x15x3 - 4,47 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)']
	pa=self.Params; v_=lambda p: float(getattr(pa,p).value); FG=v_('a08_folga')
	def escolha(outro,op,lista,dup,gi):
		tx=str(outro.value or '').strip()
		if not tx: i=int(op.value); tx=lista[i if 0<=i<len(lista) else 0]
		s=do_catalogo(CAT,tx,dup,FG,gi)
		if s: return s
		if dup and tx[0]!='2' and tx[:1].upper() in('L','U'): tx='2'+tx
		return secao(tx,FG,None,gi)
	try:
		TP=TIPOS_P[int(pa.a01_tipo.value)]; tre=TP!=TIPOS_P[0]; FI,PO=int(pa.d01_filas.value),int(pa.d03_porticos.value)
		if not(1<=FI<=20 and 1<=PO<=60): raise ValueError('Malha: ate 20 filas e 60 porticos')
		if (FI>1 and not 1<=v_('d02_vao')<=60) or (PO>1 and not 1<=v_('d04_espac')<=30): raise ValueError('Malha: confira as distancias entre filas e porticos')
		if min(v_('c01_base'),v_('c03_topo'),v_('e02_lf'),FG)<0 or v_('c02_sobra')<30 or not .5<=v_('e01_k')<=3: raise ValueError('Confira placas (sobra minima 30 mm), K (0,5 a 3) e afastamento')
		S1=escolha(pa.a07_outro,pa.a04_perfil,L_PILAR,bool(pa.a05_duplo.value) and TP!=TIPOS_P[2],(0,90,-90,180)[int(pa.a06_giro.value)] if TP!=TIPOS_P[2] else 0)
		S2=escolha(pa.b06_toutro,pa.b05_tperfil,L_ALMA,False,0) if tre else None
		HT=v_('a02_altura')*1000
		HF=v_('d05_hult')*1000 or HT
		RF=[pilar(TP,HT+(HF-HT)*(i/float(FI-1) if FI>1 else 0),S1,S2,v_('b01_largura'),v_('b02_largura2'),v_('b03_passo'),TRELICA_P[int(pa.b04_trelica.value)],v_('c01_base'),v_('c03_topo'),v_('c02_sobra'),v_('e01_k'),v_('e02_lf')*1000) for i in range(FI)]; R=RF[0]
		FV,FE=fundacao(FUND[int(pa.g01_fund.value)],R['caixa'],v_('c02_sobra'),v_('g02_bx'),v_('g03_by'),v_('g04_bh'),v_('g05_arr'),v_('g06_graute'),v_('g07_magro'),(1,2,4)[int(pa.g08_ne.value)],v_('g09_de'),v_('g10_le')*1000)
	except ValueError as e:
		texto('PILAR: '+str(e),4000); pa.obj.value=saida; pa.dados.value={'erro':'corrija o no Base e pilares'}; return
	Z0=v_('a03_cota')*1000; NP=FI*PO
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
	def inclinada(x,a,w,u):
		"secao: x -> u, y -> w x u, extrusao -> w"
		v=(w[1]*u[2]-w[2]*u[1],w[2]*u[0]-w[0]*u[2],w[0]*u[1]-w[1]*u[0]); c=flat(vs.Get3DCntr(x)); al=[a[j]*K+u[j]*c[0]+v[j]*c[1]+w[j]*c[2] for j in range(3)]
		D=math.degrees; ch=math.hypot(u[0],u[1]); rx=D(math.atan2(v[2],w[2])); ry=D(math.atan2(-u[2],ch)); rz=D(math.atan2(u[1],u[0])); cc=(c[0],c[1],c[2])
		vs.SetRot3D(x,rx,ry,rz,*cc); c=flat(vs.Get3DCntr(x)); vs.Move3DObj(x,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	etiq='C %s m'%br(HT/1000)
	def dados(h,fn,D):
		vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
		for c,t in dict({'Familia':'Pilar','Painel':etiq,'Funcao':fn,'Aco':'A definir no projeto'},**D).items(): vs.SetRField(h,REC,c,t)
		saida.append(h)
	FT={'GERDAU':'Catalogo Perfis Estruturais Gerdau','ARCELORMITTAL':'Catalogos Barras e Perfis e Perfil UDC ArcelorMittal'}
	def linear(h,fn,s,L,m):
		md=[s['ymax']-s['ymin'],(s['xmax']-s['xmin']-(FG if m==2 else 0))/m]
		if s['giro'] in(90,-90): md.reverse()
		dados(h,fn,{'Fabricante':s['fab'],'Perfil':s['nome'][1:] if m==2 else s['nome'],'kg/m':br(s['kgm']/m),'Altura mm':br(md[0],1),'Largura mm':br(md[1],1),'Area cm2':br(s['A']/100/m,3),'Origem do peso':s['origem'],'Fonte':FT.get(s['fab'],'Medidas informadas'),'Comprimento mm':'%d'%round(L),'Peso kg':br(s['kgm']/m*L/1000,3)})
	NCH=(0,4,6,8)[int(pa.c04_nchumb.value)] if v_('c01_base') else 0; DCH=(16.,19.,22.,25.,32.,38.)[int(pa.c05_dchumb.value)]; LCH=v_('c06_lchumb'); CH=chumbadores(R['caixa'],v_('c02_sobra'),NCH) if NCH else []
	kch=math.pi*DCH*DCH/4*(LCH+v_('c01_base')+60)*ACO
	for i in range(FI):
		R=RF[i]
		for j in range(PO):
			X0,Y0=i*v_('d02_vao')*1000,j*v_('d04_espac')*1000
			for p in R['pecas']:
				s=p['sec']
				if p['tipo']=='v':
					ext=[[(x+p['x']+X0,y+p['y']+Y0) for x,y in q] for q,g in p['pol'] if g>0]; furo=[[(x+p['x']+X0,y+p['y']+Y0) for x,y in q] for q,g in p['pol'] if g<0]
					for e in ext: linear(solido([e]+furo,p['z0']+Z0,p['z1']+Z0),p['fn'],s,p['comp'],len(ext))
				else:
					a,c,L=p['a'],p['c'],p['comp']; w=tuple((c[k]-a[k])/L for k in range(3)); h=solido([q for q,g in s['polis']],0,L); inclinada(h,(a[0]+X0,a[1]+Y0,a[2]+Z0),w,p['N']); linear(h,p['fn'],s,L,1)
			for fn,x0,y0,x1,y1,z0,z1,kg in R['placas']:
				h=solido([[(x0+X0,y0+Y0),(x1+X0,y0+Y0),(x1+X0,y1+Y0),(x0+X0,y1+Y0)]],z0+Z0,z1+Z0); a,b=max(x1-x0,y1-y0),min(x1-x0,y1-y0)
				dados(h,fn,{'Fabricante':'GENERICO','Perfil':'CH %sx%sx%s'%(br(a,0),br(b,0),br(z1-z0)),'Altura mm':br(a,0),'Largura mm':br(b,0),'Mesa mm':br(z1-z0),'Origem do peso':'Calculado pelo volume, aco 7,85','Fonte':'Medidas informadas','Peso kg':br(kg,3)})
			for x,y in CH:
				h=solido([[(x+X0+DCH/2*math.cos(math.pi*k/8),y+Y0+DCH/2*math.sin(math.pi*k/8)) for k in range(16)]],Z0-LCH,Z0+v_('c01_base')+60)
				dados(h,'Chumbador',{'Fabricante':'GENERICO','Perfil':'Chumbador %s mm'%br(DCH),'kg/m':br(math.pi*DCH*DCH/4*ACO*1000),'Largura mm':br(DCH),'Origem do peso':'Calculado, aco 7,85','Fonte':'Medidas informadas','Comprimento mm':'%d'%round(LCH+v_('c01_base')+60),'Peso kg':br(kch,3)})
			# planta 2D: contorno da placa e corte do pilar
			vs.BeginGroup(); L2=[]
			if v_('c01_base'):
				_,x0,y0,x1,y1=R['placas'][0][:5]; h=poli([(x0+X0,y0+Y0),(x1+X0,y0+Y0),(x1+X0,y1+Y0),(x0+X0,y1+Y0)]); L2.append((h,'Pilar-Placas'))
			for x,y in CH: h=poli([(x+X0+DCH/2*math.cos(math.pi*k/6),y+Y0+DCH/2*math.sin(math.pi*k/6)) for k in range(12)]); L2.append((h,'Pilar-Chumbadores'))
			for q,g in R['secao']: h=poli([(x+X0,y+Y0) for x,y in q]); L2.append((h,'Pilar-Perfis' if g>0 else 'Pilar-Placas'))
			for h,c in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,c); porclasse(h)
			vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Pilar-Perfis'); saida.append(h)
	# ---- concreto: registro proprio, para nao somar no aco
	RC='Concreto BR'; R=RF[0]; vol=0.
	campos(RC,[('Elemento',4),('Dimensoes',4),('Volume m3',3),('Forma m2',3),('Peso kg',3),('Painel',4),('Observacao',4)])
	def concreto(h,nome,dim,V,forma):
		vs.SetClass(h,CL.get(nome,CL['Concreto'])[0]); porclasse(h); vs.SetRecord(h,RC)
		for c,t in(('Elemento',nome),('Dimensoes',dim),('Volume m3',br(V,3)),('Forma m2',br(forma,2)),('Peso kg',br(V*2500,0)),('Painel',etiq),('Observacao','Medidas informadas; depende de sondagem e projeto de fundacoes (NBR 6122 e NBR 6118)')): vs.SetRField(h,RC,c,t)
		saida.append(h); return V
	def bloco(nome,x0,y0,x1,y1,z0,z1):
		V=(x1-x0)*(y1-y0)*(z1-z0)/1e9; return concreto(solido([[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]],z0+Z0,z1+Z0),nome,'%s x %s x %s mm'%(br(x1-x0,0),br(y1-y0,0),br(z1-z0,0)),V,0. if nome=='Concreto magro' else 2*((x1-x0)+(y1-y0))*(z1-z0)/1e6)
	XF=[i*v_('d02_vao')*1000 for i in range(FI)]; YP=[j*v_('d04_espac')*1000 for j in range(PO)]
	for X0 in XF:
		for Y0 in YP:
			for nome,x0,y0,x1,y1,z0,z1 in FV: vol+=bloco(nome,x0+X0,y0+Y0,x1+X0,y1+Y0,z0,z1)
			for x,y,z0,z1 in FE:
				de=v_('g09_de'); h=solido([[(x+X0+de/2*math.cos(math.pi*k/12),y+Y0+de/2*math.sin(math.pi*k/12)) for k in range(24)]],z0+Z0,z1+Z0); vol+=concreto(h,'Estaca','D %s x %s m'%(br(de,0),br((z1-z0)/1000)),math.pi*de*de/4*(z1-z0)/1e9,0.)
	if FV and v_('g11_vbh')>0:
		q=FV[0]; zt=q[6]; zb=zt-v_('g11_vbh'); l=v_('g12_vbl')/2; xm,ym=(q[1]+q[3])/2,(q[2]+q[4])/2
		for X0 in sorted(set([XF[0],XF[-1]])):
			for a,b in zip(YP,YP[1:]): vol+=bloco('Viga baldrame',X0+xm-l,a+q[4],X0+xm+l,b+q[2],zb,zt)
		for Y0 in sorted(set([YP[0],YP[-1]])):
			for a,b in zip(XF,XF[1:]): vol+=bloco('Viga baldrame',a+q[3],Y0+ym-l,b+q[1],Y0+ym+l,zb,zt)
	if FV:      # planta 2D do bloco
		b=[q for q in FV if q[0][:5]=='Bloco'][0]; vs.BeginGroup(); L2=[poli([(b[1]+x,b[2]+y),(b[3]+x,b[2]+y),(b[3]+x,b[4]+y),(b[1]+x,b[4]+y)]) for x in XF for y in YP]
		for h in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,'Fundacao-Concreto'); porclasse(h); vs.SetFPat(h,0)
		vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Fundacao-Concreto'); saida.append(h)
	PU=R['peso']+kch*NCH; av=[]; lm=max((r['lam'] for r in RF),key=max); PTOT=sum(r['peso']+kch*NCH for r in RF)*PO
	if max(lm)>200: av.append('Esbeltez %.0f, acima de 200'%max(lm))
	F_=[('Tipo',4,TP),('Altura m',3,HT/1000),('Perfil',4,S1['nome']),('kg/m do pilar',3,R['kgm']),('Perfil da trelica',4,S2['nome'] if tre else ''),('Quantidade',1,NP),('Peso por pilar kg',3,PU),('Peso total kg',3,PTOT),('Altura da ultima fila m',3,HF/1000),('Fundacao',4,FUND[int(pa.g01_fund.value)]),('Concreto m3',3,vol),('Area cm2',3,R['A']/100),('Raio de giracao no plano cm',3,R['rx']/10),('Raio de giracao fora do plano cm',3,R['ry']/10),('Esbeltez no plano',3,lm[0]),('Esbeltez fora do plano',3,lm[1]),('Esbeltez local do banzo',3,lm[2] if tre else 0.),('Placa de base',4,'CH %sx%sx%s'%(br(R['placas'][0][3]-R['placas'][0][1],0),br(R['placas'][0][4]-R['placas'][0][2],0),br(v_('c01_base'))) if v_('c01_base') else 'Sem'),('Chumbadores',4,'%d x %s mm, %s mm'%(NCH,br(DCH),br(LCH,0)) if NCH else 'Sem'),('Aviso',4,'; '.join(av) or 'Sem aviso de esbeltez'),('Observacao',4,'Placas e chumbadores nominais. K informado pelo usuario. No trelicado a esbeltez nao inclui a deformacao por cortante. Falta o dimensionamento (NBR 8800 ou NBR 14762) pelo responsavel tecnico')]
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
			PS='Pilar_Metalico_BR'; pn=lambda a: a.replace('kg/m','kg_m').replace(' ','_'); ent='IfcColumn' if NP==1 else 'IfcElementAssembly'
			if not vs.IFC_IsPsetDefined(PS):
				vs.IFC_DefPsetBegin(PS)
				for a,t,v in F_: vs.IFC_DefPsetAddMember(PS,pn(a),{4:'IfcText',3:'IfcReal',1:'IfcInteger'}[t])
				vs.IFC_DefPsetEnd(PS)
			if vs.IFC_GetIFCEntity2(po)[2]!=ent: vs.IFC_SetIFCEntity(po,ent)
			vs.IFC_AttachPset(po,PS); vs.IFC_SetEntityProp(po,'Name','Pilar %s %s m'%(S1['nome'],br(HT/1000))); vs.IFC_SetEntityProp(po,'ObjectType','COLUMN')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.f01_legenda.value:
		s='PILAR %s%s  h=%s m  %s kg'%(S1['nome'],' trelicado' if TP==TIPOS_P[1] else ' em caixa' if tre else '',br(HT/1000),br(PU,0))
		if NP>1: s+='  x %d = %s kg'%(NP,br(PTOT,0))
		if vol: s+='\r%s m3 de concreto'%br(vol,1)
		if av: s+='\r'+'; '.join(av)
		h=texto(s,4000); vs.HMove(h,R['caixa'][0]*K,(R['caixa'][1]-v_('c02_sobra')-800)*K)
	pa.obj.value=saida
	pa.dados.value={'vao':v_('d02_vao') if FI>1 else 0.,'filas':FI,'porticos':PO,'espac':v_('d04_espac'),'cota':v_('a03_cota'),'hpilar':HT/1000,'hult':HF/1000,'meio':max(-R['caixa'][0],R['caixa'][2])}
