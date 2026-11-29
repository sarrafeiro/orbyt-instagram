"""Semana 30/11 a 06/12/2026, refeita em 29/11 na LINHA NOVA pedida pelo Matheus:
cozinha de gente rica, bem organizada, receitas diferentes, ingrediente sofisticado liberado.
Fotos: Runway (nano-banana-pro, 3:4, 2K), em nuprato/tiktok/cenas/runway__cena__*.
Calendário: 2 posts seg/qua/sex (12:40 e 18:40), 1 post ter/qui (18:40), sáb 10:40, dom 17:40.
python3 carrossel.py posts/semana_2026_11_30.py
"""
import os as _os, sys; sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from carrossel import ficha, busca, numero, lista, par

CENAS = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tiktok', 'cenas')
def rw(nome, v=1): return f'{CENAS}/runway__cena__{nome}__3x4__v{v}.jpg'

FIM = dict(tipo='final', titulo='Bora fazer o seu?', texto='Fala o prato. O NuPrato adapta pra sua cozinha e te guia até o fim.')

POSTS = [
# 45. Seg 30/11 12:40, educação, capa carimbo MITO (creme)
('45-risoto-mito', [
    dict(tema='creme', carimbo=('MITO', 'mito'), t=92, titulo='"Risoto tem que mexer<br><em>sem&nbsp;parar."</em>'),
    dict(tema='escuro', olho='Por que é mito', titulo='Quem faz o creme<br><em>é o&nbsp;arroz.</em>',
         texto='O amido do arbóreo solta com caldo quente e mexidas de vez em quando. Ficar 30 minutos colado no fogão não muda o resultado.'),
    dict(tema='papel', olho='O que importa de verdade', titulo='Risoto cremoso', cima=True,
         visual=ficha('Faz assim', ['arroz arbóreo ou carnaroli', 'caldo sempre quente', 'concha a concha', 'manteiga gelada e parmesão no fim'], numero='45', rot=1, rodape='desliga ainda al dente')),
    dict(tema='creme', olho='O toque final', titulo='<em>Mantecatura.</em>',
         texto='Fogo desligado, manteiga gelada e parmesão, e mexe com vigor por um minuto. É isso que deixa o risoto brilhando.'),
    dict(tema='verde', olho='Pra qualquer risoto', titulo='Cê escolhe o sabor.<br><em>Ele guia o&nbsp;ponto.</em>',
         texto='Limão-siciliano, cogumelos, abóbora com gorgonzola: o NuPrato adapta a receita pra sua cozinha e te guia até servir.', nota='salva pro próximo risoto'),
    FIM,
]),

# 46. Seg 30/11 18:40, organização, capa foto
('46-mise-en-place', [
    dict(tema='foto', foto=rw('miseenplace', 2), fy=40, baixo=True, t=88, titulo='Cozinha organizada<br><em>começa antes do&nbsp;fogo.</em>'),
    dict(tema='creme', olho='Mise en place', titulo='Tudo no lugar<br><em>antes de&nbsp;começar.</em>',
         texto='É assim que cozinha profissional trabalha: corta, mede e separa tudo primeiro. Depois o fogão é só montar.'),
    dict(tema='papel', olho='Na prática', titulo='Antes de acender', cima=True,
         visual=ficha('Separa assim', ['lê a receita inteira', 'corta e mede em potinhos', 'panela e utensílio à mão', 'limpa enquanto espera'], numero='46', rot=-1)),
    dict(tema='escuro', olho='Por que funciona', titulo='Nada queima<br><em>enquanto cê&nbsp;pica.</em>',
         texto='Alho dourando não espera cebola sendo cortada. Com tudo pronto, cada etapa entra na hora certa.'),
    dict(tema='verde', olho='Como o NuPrato ajuda', titulo='Cê fala o prato.<br><em>Ele te guia do preparo ao&nbsp;prato.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e te guia passo a passo até servir.', nota='marca quem cozinha bagunçando tudo'),
    FIM,
]),

# 47. Ter 01/12 18:40, receita para receber, capa ficha (papel)
('47-burrata', [
    dict(tema='papel', selo='Entrada em 20 minutos', titulo='Burrata com<br><em>tomate&nbsp;assado.</em>', t=92, cima=True,
         visual=ficha('Pra 4 pessoas', ['1 burrata', '300 g de tomate-cereja', 'azeite, alho e flor de sal', 'pesto e pão de fermentação natural'], numero='47', rot=-1.2)),
    dict(tema='foto', foto=rw('burrata'), fy=50, baixo=True, olho='O resultado', t=84, titulo='Cara de restaurante.<br><em>Feita em&nbsp;casa.</em>'),
    dict(tema='creme', olho='Passo 1', titulo='Tomate<br><em>no forno&nbsp;quente.</em>',
         texto='Tomate-cereja com azeite, alho fatiado e sal, forno a 200 °C por uns 15 minutos, até estourar e caramelizar.'),
    dict(tema='escuro', olho='Passo 2', titulo='Burrata<br><em>no&nbsp;centro.</em>',
         texto='Tira da geladeira meia hora antes. Abre no prato, cerca com os tomates e o caldinho da assadeira, pesto em colheradas.'),
    dict(tema='papel', olho='Finaliza', titulo='O detalhe que&nbsp;muda', cima=True,
         visual=ficha('Por cima', ['flor de sal', 'pimenta moída na hora', 'fio de azeite bom', 'folhas de manjericão'], rot=1, rodape='pão tostado do lado')),
    dict(tema='verde', olho='Recebendo gente?', titulo='Cê fala pra quantos.<br><em>Ele ajusta a&nbsp;entrada.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e te guia até servir.', nota='salva pro próximo jantar'),
    FIM,
]),

# 48. Qua 02/12 12:40, mecanismo, capa foto
('48-salmao', [
    dict(tema='foto', foto=rw('salmao'), fy=60, t=86, titulo='Tinha salmão, aspargos<br><em>e meio&nbsp;limão.</em>'),
    dict(tema='papel', olho='Cê fala assim', titulo='Do jeito que&nbsp;tá.', cima=True,
         visual=ficha('O que cê contou', ['2 postas de salmão', 'um maço de aspargos', 'meio limão-siciliano', 'jantar pra 2, air fryer e fogão'], numero='48', rot=1.2)),
    dict(tema='escuro', olho='O que ele faz', titulo='Monta o jantar<br><em>com o que&nbsp;tem.</em>',
         texto='Salmão selado pela pele, aspargos na air fryer e um molho rápido de manteiga e limão. E explica cada escolha.'),
    dict(tema='creme', olho='O ponto', titulo='Pele crocante,<br><em>centro&nbsp;suculento.</em>',
         texto='Frigideira bem quente, pele pra baixo e paciência. O NuPrato te guia no ponto de cada etapa.'),
    dict(tema='verde', olho='Como funciona', titulo='Fala o prato.<br><em>Conta o que&nbsp;tem.</em>',
         texto='Quantas pessoas, o que tem na geladeira e na cozinha. A receita vem pra sua casa.'),
    FIM,
]),

# 49. Qua 02/12 18:40, educação, capa antes e depois (papel)
('49-carbonara', [
    dict(tema='papel', titulo='Carbonara<br><em>não leva creme de&nbsp;leite.</em>', t=80, cima=True,
         visual=par(ficha('Carbonara', [('x', 'creme de leite'), ('x', 'presunto'), ('x', 'queijo de pacote')], rot=-2, fita=False),
                    ficha('Carbonara', ['gemas', 'guanciale', 'pecorino', 'pimenta-do-reino'], rot=1.5, fita=False),
                    rot_a='Como fazem por aí', rot_b='A original')),
    dict(tema='escuro', olho='O segredo', titulo='O creme vem<br><em>da&nbsp;gema.</em>',
         texto='Gema batida com queijo vira um creme sedoso quando encontra a massa quente. Sem creme de leite nenhum.'),
    dict(tema='creme', olho='Passo 1', titulo='Guanciale<br><em>crocante.</em>',
         texto='Corta em tiras e doura na frigideira sem óleo, em fogo médio. A gordura que solta é o tempero do prato.'),
    dict(tema='papel', olho='Passo 2', titulo='Fora do&nbsp;fogo', cima=True,
         visual=ficha('Faz assim', ['massa al dente na frigideira', 'desliga o fogo', 'gemas com pecorino', 'água da massa aos poucos'], rot=-1, rodape='mexe rápido pra não talhar')),
    dict(tema='verde', olho='Sem guanciale?', titulo='Cê conta o que tem.<br><em>Ele adapta a&nbsp;receita.</em>',
         texto='Pancetta, bacon, parmesão no lugar do pecorino: o NuPrato troca e explica o que muda.'),
    FIM,
]),

# 50. Qui 03/12 18:40, receber, capa foto
('50-file-ao-vinho', [
    dict(tema='foto', foto=rw('file'), fy=55, t=86, titulo='Jantar pra impressionar<br><em>em 30&nbsp;minutos.</em>'),
    dict(tema='creme', olho='O cardápio', titulo='Filé ao molho<br><em>de vinho&nbsp;tinto.</em>',
         texto='Medalhão selado, molho feito na mesma frigideira e purê de batata com manteiga. Três etapas, nenhuma correria.'),
    dict(tema='papel', olho='O que vai', titulo='Filé ao vinho', cima=True,
         visual=ficha('Pra 2 pessoas', ['2 medalhões de filé mignon', '1 taça de vinho tinto seco', '1 chalota ou cebola roxa', 'manteiga gelada e tomilho'], numero='50', rot=1)),
    dict(tema='escuro', olho='Passo 1', titulo='Sela e<br><em>deixa&nbsp;descansar.</em>',
         texto='Frigideira bem quente, 3 a 4 minutos de cada lado pro ao ponto. Descansa 5 minutos antes de fatiar.'),
    dict(tema='creme', olho='Passo 2', titulo='O molho<br><em>vem do&nbsp;fundo.</em>',
         texto='Na mesma frigideira, chalota, vinho pra soltar o fundo e reduz pela metade. Desliga e junta manteiga gelada.'),
    dict(tema='verde', olho='Dica de quem recebe', titulo='Cê fala o jantar.<br><em>Ele te guia até&nbsp;servir.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e pra quantos vão jantar.', nota='marca quem vai ganhar esse jantar'),
    FIM,
]),

# 51. Sex 04/12 12:40, educação, capa número (creme)
('51-tres-tecnicas', [
    dict(tema='creme', titulo='', centro=True,
         visual=numero('3', 'técnicas de chef que mudam qualquer prato em casa', tam=440)),
    dict(tema='escuro', olho='Técnica 1', titulo='Selar<br><em>sem&nbsp;mexer.</em>',
         texto='Carne na frigideira bem quente e paciência. A crosta dourada é sabor, e ela só forma se cê deixar quieto.'),
    dict(tema='creme', olho='Técnica 2', titulo='Emulsionar com<br><em>a água da&nbsp;massa.</em>',
         texto='Uma concha da água do cozimento no molho deixa ele liso e grudado na massa. O amido faz o trabalho.'),
    dict(tema='verde', olho='Técnica 3', titulo='Manteiga gelada<br><em>no&nbsp;fim.</em>',
         texto='Fogo desligado, cubinhos de manteiga gelada no molho, mexendo. Ele engrossa e ganha brilho de restaurante.'),
    dict(tema='papel', olho='Tudo junto', titulo='Cê fala o prato.<br><em>Ele te guia na&nbsp;técnica.</em>',
         texto='O NuPrato te guia passo a passo, com o ponto de cada etapa.', nota='qual cê ainda não fazia?'),
    FIM,
]),

# 52. Sex 04/12 18:40, comunidade e dezembro, capa foto
('52-ceia-diferente', [
    dict(tema='foto', foto=rw('ceia'), fy=55, t=88, titulo='Esse ano a ceia<br><em>vai ser&nbsp;diferente?</em>'),
    dict(tema='creme', olho='Chega de repetir', titulo='Todo ano<br><em>o mesmo&nbsp;cardápio.</em>',
         texto='Peru seco, arroz à grega, uva-passa que ninguém pediu. Dá pra manter a tradição e trocar o protagonista.'),
    dict(tema='papel', olho='Ideias pra mesa', titulo='Cardápio novo', cima=True,
         visual=ficha('Escolhe o seu', [('o', 'lombo em crosta de ervas'), ('o', 'arroz com amêndoas'), ('o', 'burrata com figo'), ('o', 'pavlova de frutas vermelhas')], numero='52', rot=-1)),
    dict(tema='escuro', olho='Medo de errar na noite?', titulo='Testa antes<br><em>num fim de&nbsp;semana.</em>',
         texto='Prato novo na ceia pede ensaio. Faz uma vez, acerta o tempero e chega no dia 24 com segurança.'),
    dict(tema='verde', olho='Como o NuPrato ajuda', titulo='Cê fala o prato.<br><em>Ele ajusta pra sua&nbsp;mesa.</em>',
         texto='Quantidade, forno e o que faltar, com o passo a passo até servir.', nota='comenta o prato novo da sua ceia'),
    FIM,
]),

# 53. Sáb 05/12 10:40, receita de fim de semana e oferta, capa texto gigante (creme)
('53-ovos-turcos', [
    dict(tema='creme', selo='Brunch de sábado', t=96, titulo='Ovos turcos.<br><em>O brunch que ninguém faz em&nbsp;casa.</em>'),
    dict(tema='foto', foto=rw('ovosturcos'), fy=55, baixo=True, olho='O prato', t=80, titulo='Iogurte, ovo pochê<br><em>e manteiga de&nbsp;páprica.</em>'),
    dict(tema='papel', olho='O que vai', titulo='Pra 2 pessoas', cima=True,
         visual=ficha('Ovos turcos', ['200 g de iogurte grego', '1 dente de alho ralado', '4 ovos', 'manteiga e páprica'], numero='53', rot=1, rodape='endro ou cebolinha por cima')),
    dict(tema='escuro', olho='Passo 1', titulo='Pochê<br><em>sem&nbsp;drama.</em>',
         texto='Água quase fervendo, um fio de vinagre, ovo quebrado numa xícara e deslizado devagar. Uns 3 minutos e tira com escumadeira.'),
    dict(tema='creme', olho='Passo 2', titulo='Monta<br><em>e&nbsp;derrama.</em>',
         texto='Iogurte com alho e sal no fundo do prato, ovos por cima e a manteiga derretida com páprica bem quente. Pão tostado do lado.'),
    dict(tema='verde', olho='Fim de semana', titulo='Escolhe o prato.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e te guia até servir.'),
    FIM,
]),

# 54. Dom 06/12 17:40, receita de domingo e mecanismo, capa foto
('54-ossobuco', [
    dict(tema='foto', foto=rw('ossobuco'), fy=50, t=86, titulo='Ossobuco de domingo<br><em>na panela de&nbsp;pressão.</em>'),
    dict(tema='escuro', olho='O problema', titulo='Receita italiana<br><em>pede a tarde&nbsp;toda.</em>',
         texto='Ossobuco clássico cozinha devagar por horas. Na pressão, fica macio em menos de uma hora.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 4 pessoas', cima=True,
         visual=ficha('Ossobuco', ['4 fatias de ossobuco', 'cebola, cenoura e salsão', '1 taça de vinho tinto', 'tomate pelado e caldo'], numero='54', rot=-1)),
    dict(tema='creme', olho='Passo 1', titulo='Doura<br><em>e&nbsp;deglaceia.</em>',
         texto='Ossobuco passado na farinha e dourado dos dois lados. Refoga os legumes no mesmo fundo e solta tudo com o vinho.'),
    dict(tema='verde', olho='Passo 2', titulo='Pressão<br><em>e&nbsp;paciência.</em>',
         texto='Volta a carne, tomate e caldo até quase cobrir. Uns 40 minutos depois de pegar pressão, até soltar do osso.'),
    dict(tema='escuro', olho='Pra servir', titulo='Gremolata<br><em>por&nbsp;cima.</em>',
         texto='Salsinha, raspas de limão e alho bem picadinhos. Serve com risoto, polenta cremosa ou purê.'),
    dict(tema='papel', olho='Sem pressão em casa?', titulo='Cê conta a panela.<br><em>Ele muda o&nbsp;tempo.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e explica o que mudou.', nota='marca quem faz o almoço de domingo'),
    FIM,
]),
]
