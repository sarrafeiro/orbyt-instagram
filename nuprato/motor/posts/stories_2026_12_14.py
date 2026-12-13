"""Stories de 14/12 a 20/12/2026 (linha alto padrão, semana antes do Natal). python3 posts/stories_2026_12_14.py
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
 dict(nome='s01-seg-frase', tema='verde', olho='Semana do Natal', titulo='Ceia boa começa<br><em>antes do&nbsp;dia 24.</em>', t=88,
      sub='Cê fala o cardápio. O NuPrato te guia em cada receita.', pe=LB),
 dict(nome='s02-seg-post', tema='escuro', olho='Post novo', titulo='Carne não tem<br><em>poro pra&nbsp;fechar.</em>', t=90,
      capa=f'{S}/65-selar-a-carne/01.png', pe=PN),
 dict(nome='s03-ter-ficha', tema='papel', olho='Salva esse', titulo='Sem creme de leite fresco?', t=88,
      visual=ficha('Faz assim', ['creme de leite de lata gelado', 'sem o soro, só a parte grossa', 'bate pouco, com açúcar'], rodape='não chega no ponto de chantilly firme'), pe=MT),
 dict(nome='s04-ter-post', tema='creme', olho='Post novo', titulo='Biscoito<br><em>só&nbsp;mergulha.</em>', t=104,
      capa=f'{S}/67-tiramisu/01.png', pe=PN),
 dict(nome='s05-qua-frase', tema='escuro', olho='No meio da semana', titulo='Vem mais gente?<br><em>A receita vai&nbsp;junto.</em>', t=88,
      sub='Cê fala pra quantos. O NuPrato refaz a conta.', pe=LB),
 dict(nome='s06-qua-post', tema='verde', olho='Post novo', titulo='Sal e tempo<br><em>não&nbsp;dobram.</em>', t=104,
      capa=f'{S}/68-ceia-pra-10/01.png', pe=PN),
 dict(nome='s07-qui-ficha', tema='papel', olho='Salva esse', titulo='Sem castanha de caju?', t=96,
      visual=ficha('Faz assim', ['amêndoa laminada tostada', 'ou nozes picadas', 'tosta na frigideira seca'], rodape='tostar é o que dá o crocante'), pe=MT),
 dict(nome='s08-qui-post', tema='creme', olho='Post novo', titulo='Tempera<br><em>na hora de&nbsp;servir.</em>', t=100,
      capa=f'{S}/70-salada-da-ceia/01.png', pe=PN),
 dict(nome='s09-sex-frase', tema='escuro', olho='Faltam 6 dias', titulo='Divide a ceia<br><em>em 3&nbsp;dias.</em>', t=96,
      sub='O dia 24 fica leve.', pe=LB),
 dict(nome='s10-sex-post', tema='verde', olho='Post novo', titulo='Dia 23:<br><em>o que melhora de um dia pro&nbsp;outro.</em>', t=84,
      capa=f'{S}/71-ceia-sem-correria/01.png', pe=PN),
 dict(nome='s11-sab-oferta', tema='verde', selo=True, titulo='Escolhe o prato<br>da sua ceia.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>', t=78, pe=LB),
 dict(nome='s12-sab-post', tema='escuro', olho='Post novo', titulo='Menos prato,<br><em>mais&nbsp;cuidado.</em>', t=104,
      capa=f'{S}/73-ceia-pequena/01.png', pe=PN),
 dict(nome='s13-dom-ficha', tema='papel', olho='Domingo', titulo='Sem amido de milho pro merengue?', t=84,
      visual=ficha('Faz assim', ['pode deixar de fora', 'o merengue fica mais seco por dentro', 'vinagre ou limão continuam'], rodape='o miolo macio vem do amido'), pe=MT),
 dict(nome='s14-dom-frase', tema='creme', olho='Domingo à noite', titulo='Última semana<br><em>antes da&nbsp;ceia.</em>', t=100,
      sub='Cê fala o prato. O NuPrato te guia até servir.', pe=LB),
]
render(L, f'{S}/stories-2026-12-14')
