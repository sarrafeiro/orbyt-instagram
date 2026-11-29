"""Stories de 30/11 a 06/12/2026 (linha nova: cozinha organizada e receitas diferentes). python3 posts/stories_2026_11_30.py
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
 dict(nome='s01-seg-frase', tema='verde', olho='Começo de semana', titulo='Cozinha organizada,<br><em>semana&nbsp;leve.</em>', t=92,
      sub='Separa tudo antes de acender o fogo.', pe=LB),
 dict(nome='s02-seg-post', tema='escuro', olho='Post novo', titulo='Quem faz o creme<br><em>é o&nbsp;arroz.</em>', t=96,
      capa=f'{S}/45-risoto-mito/01.png', pe=PN),
 dict(nome='s03-ter-ficha', tema='papel', olho='Salva esse', titulo='Sem vinho branco pro risoto?', t=84,
      visual=ficha('Faz assim', ['só caldo bem quente', 'um fio de limão no fim', 'raspas de limão-siciliano'], rodape='a acidez fica no lugar'), pe=MT),
 dict(nome='s04-ter-post', tema='creme', olho='Post novo', titulo='Cara de restaurante.<br><em>Feita em&nbsp;casa.</em>', t=90,
      capa=f'{S}/47-burrata/01.png', pe=PN),
 dict(nome='s05-qua-frase', tema='escuro', olho='Na geladeira', titulo='Fala o que tem.<br><em>Ele monta o&nbsp;jantar.</em>', t=96,
      sub='O NuPrato adapta a receita pra sua cozinha.', pe=LB),
 dict(nome='s06-qua-post', tema='verde', olho='Post novo', titulo='Pele crocante,<br><em>centro&nbsp;suculento.</em>', t=92,
      capa=f'{S}/48-salmao/01.png', pe=PN),
 dict(nome='s07-qui-ficha', tema='papel', olho='Salva esse', titulo='Sem pinoli pro pesto?', t=92,
      visual=ficha('Faz assim', ['castanha de caju', 'ou nozes', 'tostadas na frigideira seca'], rodape='o sabor fica mais suave'), pe=MT),
 dict(nome='s08-qui-post', tema='creme', olho='Post novo', titulo='O molho<br><em>vem do&nbsp;fundo.</em>', t=100,
      capa=f'{S}/50-file-ao-vinho/01.png', pe=PN),
 dict(nome='s09-sex-frase', tema='escuro', olho='Dezembro', titulo='Ceia nova,<br><em>tradição&nbsp;mantida.</em>', t=100,
      sub='Testa o prato novo antes do dia 24.', pe=LB),
 dict(nome='s10-sex-post', tema='verde', olho='Post novo', titulo='Manteiga gelada<br><em>no&nbsp;fim.</em>', t=100,
      capa=f'{S}/51-tres-tecnicas/01.png', pe=PN),
 dict(nome='s11-sab-oferta', tema='verde', selo=True, titulo='Escolhe o brunch do sábado.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>', t=78, pe=LB),
 dict(nome='s12-sab-post', tema='escuro', olho='Post novo', titulo='Pochê<br><em>sem&nbsp;drama.</em>', t=104,
      capa=f'{S}/53-ovos-turcos/01.png', pe=PN),
 dict(nome='s13-dom-ficha', tema='papel', olho='Domingo de risoto', titulo='Sem parmesão?', t=100,
      visual=ficha('Faz assim', ['grana padano', 'ou pecorino, com menos sal', 'sempre ralado na hora'], rodape='derrete igual no risoto'), pe=MT),
 dict(nome='s14-dom-frase', tema='creme', olho='Domingo à noite', titulo='Semana nova,<br><em>receita&nbsp;nova.</em>', t=100,
      sub='Cê fala o prato. O NuPrato te guia até servir.', pe=LB),
]
render(L, f'{S}/stories-2026-11-30')
