"""Stories de 30/11 a 06/12/2026. python3 posts/stories_2026_11_30.py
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
 # seg 11:10 frase
 dict(nome='s01-seg-frase', tema='verde', olho='Começo de semana', titulo='Feijão bom<br><em>começa&nbsp;cedo.</em>', t=100,
      sub='Deixa de molho de manhã. À noite ele cozinha mais rápido.', pe=LB),
 # seg 17:10 anuncia o 45
 dict(nome='s02-seg-post', tema='escuro', olho='Post novo', titulo='Sal no feijão?<br><em>Pode&nbsp;pôr.</em>', t=100,
      capa=f'{S}/45-sal-feijao/01.png', pe=PN),
 # ter 11:10 ficha de troca
 dict(nome='s03-ter-ficha', tema='papel', olho='Salva esse', titulo='Sem cebola?', t=100,
      visual=ficha('Faz assim', ['mais alho, bem dourado', 'cebolinha picada', 'pimentão, se tiver'], rodape='refoga com calma'), pe=MT),
 # ter 17:10 anuncia o 47
 dict(nome='s04-ter-post', tema='creme', olho='Post novo', titulo='Pudim quente<br><em>quebra.</em>', t=100,
      capa=f'{S}/47-pudim-pressao/01.png', pe=PN),
 # qua 11:10 frase
 dict(nome='s05-qua-frase', tema='escuro', olho='Do seu jeito', titulo='Fala o prato<br><em>como cê&nbsp;chama.</em>', t=100,
      sub='O NuPrato adapta a receita pra sua cozinha.', pe=LB),
 # qua 17:10 anuncia o 48
 dict(nome='s06-qua-post', tema='verde', olho='Post novo', titulo='Fogão, forno<br><em>ou&nbsp;pressão?</em>', t=100,
      capa=f'{S}/48-tres-coisas/01.png', pe=PN),
 # qui 11:10 ficha de troca
 dict(nome='s07-qui-ficha', tema='papel', olho='Salva esse', titulo='Sem limão pro tempero?', t=88,
      visual=ficha('Faz assim', ['um pouco de vinagre', 'começa com menos e prova', 'alho e sal como sempre'], rodape='funciona no tempero da carne'), pe=MT),
 # qui 17:10 anuncia o 50
 dict(nome='s08-qui-post', tema='creme', olho='Post novo', titulo='Pão de ontem<br><em>vira&nbsp;rabanada.</em>', t=96,
      capa=f'{S}/50-pao-amanhecido/01.png', pe=PN),
 # sex 11:10 frase (dezembro)
 dict(nome='s09-sex-frase', tema='escuro', olho='Dezembro', titulo='Ceia boa<br><em>é a que cabe na&nbsp;mesa.</em>', t=96,
      sub='O NuPrato ajusta a receita pra quantos vão comer.', pe=LB),
 # sex 17:10 anuncia o 51
 dict(nome='s10-sex-post', tema='verde', olho='Post novo', titulo='Receita de ceia<br><em>é pra&nbsp;12.</em>', t=100,
      capa=f'{S}/51-ceia-pra-4/01.png', pe=PN),
 # sáb 09:10 oferta com selo
 dict(nome='s11-sab-oferta', tema='verde', selo=True, titulo='Escolhe a receita do fim de semana.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>', t=74, pe=LB),
 # sáb 18:10 anuncia o 53
 dict(nome='s12-sab-post', tema='escuro', olho='Post novo', titulo='Uma panela,<br><em>pouca&nbsp;louça.</em>', t=100,
      capa=f'{S}/53-galinhada/01.png', pe=PN),
 # dom 10:10 ficha de troca
 dict(nome='s13-dom-ficha', tema='papel', olho='Domingo de almoço', titulo='Sem açafrão?', t=100,
      visual=ficha('Faz assim', ['colorau no lugar', 'meia colher já colore', 'o gosto muda um pouco'], rodape='a cor fica igual'), pe=MT),
 # dom 18:10 frase
 dict(nome='s14-dom-frase', tema='creme', olho='Domingo à noite', titulo='Marmita pronta,<br><em>semana&nbsp;leve.</em>', t=96,
      sub='Cê fala o prato e quantas. O NuPrato faz a conta.', pe=LB),
]
render(L, f'{S}/stories-2026-11-30')
