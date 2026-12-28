# Elemento Estrutural: perfis nacionais para Vectorworks

Perfis metálicos de fabricantes brasileiros para o Vectorworks 2027 (Windows), com o **peso linear (kg/m)** visível, e geração de steel frame a partir da ferramenta Parede.

> Serve para modelagem e quantitativo. Não faz dimensionamento estrutural; o projeto precisa de responsável técnico.

## Conteúdo

| Pasta | O que tem |
|---|---|
| `dados/` | 88 perfis W e HP da Gerdau: medidas, área e kg/m do catálogo |
| `vwx_perfis/instalar_perfis.py` | Coloca os perfis na janela Select Steel Shape |
| `vwx_perfis/biblioteca.py` | Pastas por fabricante, símbolos, registro, IFC e quantitativo |
| `vwx_perfis/lsf_vwx.py` | Steel frame: lê a parede, cria as peças e a lista de corte |
| `comandos/` | Scripts dos comandos de menu: criar biblioteca, atualizar peças, steel frame da parede |
| `testes/` | Testes que rodam fora do Vectorworks |

## Instalar

1. Baixe o repositório (Code > Download ZIP) e copie o conteúdo para
   `%APPDATA%\Nemetschek\Vectorworks\2027\Plug-ins\Perfis-BR`.
2. **Perfis Gerdau:** com Python 3 instalado, rode `python vwx_perfis\instalar_perfis.py` nessa pasta e reinicie o Vectorworks. Eles ficam no topo da série **AISC (Metric)** do Wide Flange, por exemplo `GERDAU W 310x38,7 - 38,7 kg/m`. A janela não aceita séries novas. A pasta do programa não é alterada.
3. **Comandos:** em Tools > Plug-ins > Plug-in Manager, crie um comando de menu (Menu Command) em Python para cada arquivo de `comandos/`, cole o conteúdo e adicione-o ao seu espaço de trabalho.

## Biblioteca, registro e IFC

- **Pastas:** `GERDAU` (Perfis W; Perfis HP e W (H)) e `SULMODULOS` (Montantes Ue; Guias U).
- **Registro `Perfil estrutural BR`:** fabricante, família, perfil, kg/m, medidas, área, aço, origem do peso, fonte, painel, função, comprimento e peso.
- **IFC:** peças de steel frame são `IfcMember`; as demais mantêm a entidade que o Vectorworks define. Recebem o conjunto comum da entidade, `Pset_ManufacturerTypeInformation` e `Perfil_Estrutural_BR`, com o peso linear.
- **Depois de mudar perfil ou comprimento,** rode o comando de atualizar peças: registro e IFC não se atualizam sozinhos.

## Usar o steel frame

Selecione as paredes na camada ativa e rode o comando. Cada parede vira um painel (P01, P02...) com guias, montantes a cada 400 mm, ombreiras e vergas. As peças recebem o registro `Perfil estrutural BR`, e a planilha `Lista de corte LSF` soma comprimento e peso. Rodar de novo na mesma parede cria outro painel; apague o anterior antes.

## Origem dos pesos

- **Gerdau W e HP:** kg/m publicado no catálogo Perfis Estruturais Gerdau.
- **Sulmódulos 90 x 0,95:** kg/m **calculado** pela seção com aço de 7,85 t/m³ e cantos vivos: 1,43 (montante) e 1,27 (guia). Não é valor publicado pelo fabricante.

## Situação

- Testado no Vectorworks 2027: biblioteca, registro, IFC das peças, planilhas e painel numa parede com um vão, tudo por script.
- Ainda não testado: os comandos pelo menu, a exportação do arquivo IFC e paredes com portas e janelas da biblioteca.
- A fazer: bloqueadores, fitas de contraventamento, furos, outros perfis (cantoneiras, U, I, tubos, U e Z dobrados) e outros fabricantes.

Os nomes dos fabricantes identificam a origem das medidas; este projeto não tem vínculo com eles.
