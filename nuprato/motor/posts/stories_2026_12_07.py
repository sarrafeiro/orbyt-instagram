"""Stories de 07/12 a 13/12/2026 (linha nova). python3 posts/stories_2026_12_07.py
Seg, qua e sex: o das 17:10 anuncia o post das 12:40 (já no ar). Ter e qui: anuncia o das 18:40. Sáb 18:10 anuncia o de 10:40.
"""
import os as _os, sys; RAIZ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))); sys.path.insert(0, RAIZ)
from story import render
from carrossel import ficha
S = RAIZ + '/saida'
PN = 'post novo no perfil'
LB = 'link na bio'
MT = 'mais trocas no perfil'
L = [
 dict(nome='s01-seg-frase', tema='verde', olho='Começo de semana', titulo='Geladeira em ordem,<br><em>jantar sem&nbsp;correria.</em>', t=88,
      sub='Abre a porta e o cardápio aparece.', pe=LB),
 dict(nome='s02-seg-post', tema='escuro', olho='Post novo', titulo='Pimenta tostada,<br><em>queijo em&nbsp;pasta.</em>', t=84,
      capa=f'{S}/55-cacio-e-pepe/01.png', pe=PN),
 dict(nome='s03-ter-ficha', tema='papel', olho='Salva esse', titulo='Sem chalota?', t=100,
      visual=ficha('Faz assim', ['cebola roxa bem picadinha', 'ou a parte branca do alho-poró', 'em fogo baixo, sem dourar'], rodape='sabor mais suave que cebola comum'), pe=MT),
 dict(nome='s04-ter-post', tema='creme', olho='Post novo', titulo='Cremoso, cítrico<br><em>e&nbsp;leve.</em>', t=100,
      capa=f'{S}/57-risoto-limao-camarao/01.png', pe=PN),
 dict(nome='s05-qua-frase', tema='escuro', olho='No meio da semana', titulo='Cogumelo, massa e limão?<br><em>Já é&nbsp;jantar.</em>', t=86,
      sub='Conta o que tem. O NuPrato monta a receita.', pe=LB),
 dict(nome='s06-qua-post', tema='verde', olho='Post novo', titulo='Cogumelo dourado<br><em>não&nbsp;aguado.</em>', t=96,
      capa=f'{S}/58-tinha-cogumelo/01.png', pe=PN),
 dict(nome='s07-qui-ficha', tema='papel', olho='Salva esse', titulo='Sem tomilho fresco?', t=96,
      visual=ficha('Faz assim', ['tomilho seco, um terço da quantidade', 'ou alecrim fresco bem picadinho', 'erva seca entra no começo'], rodape='erva fresca vai no fim'), pe=MT),
 dict(nome='s08-qui-post', tema='creme', olho='Post novo', titulo='Queijo fora da geladeira<br><em>meia hora&nbsp;antes.</em>', t=90,
      capa=f'{S}/60-tabua-de-frios/01.png', pe=PN),
 dict(nome='s09-sex-frase', tema='escuro', olho='Dezembro', titulo='Na ceia,<br><em>todo mundo&nbsp;brinda.</em>', t=80,
      sub='Drink bonito também pode ser sem álcool.', pe=LB),
 dict(nome='s10-sex-post', tema='verde', olho='Post novo', titulo='Maracujá, hortelã<br><em>e&nbsp;tônica.</em>', t=100,
      capa=f'{S}/61-drinks-sem-alcool/01.png', pe=PN),
 dict(nome='s11-sab-oferta', tema='verde', selo=True, titulo='Escolhe a sobremesa do sábado.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>', t=78, pe=LB),
 dict(nome='s12-sab-post', tema='escuro', olho='Post novo', titulo='Aquece,<br><em>não&nbsp;ferve.</em>', t=104,
      capa=f'{S}/63-panna-cotta/01.png', pe=PN),
 dict(nome='s13-dom-ficha', tema='papel', olho='Domingo de massa', titulo='Sem pecorino?', t=100,
      visual=ficha('Faz assim', ['parmesão ralado bem fino', 'menos sal na água da massa', 'pimenta-do-reino moída na hora'], rodape='fica mais suave, mas fica bom'), pe=MT),
 dict(nome='s14-dom-frase', tema='creme', olho='Domingo à noite', titulo='Planeja o jantar<br><em>da semana&nbsp;hoje.</em>', t=100,
      sub='Cê fala o prato. O NuPrato te guia até servir.', pe=LB),
]
render(L, f'{S}/stories-2026-12-07')
