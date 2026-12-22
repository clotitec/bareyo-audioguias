"""Añade a es/NN.html y en/NN.html el texto de cada audioguía, sacado de guiones.json. Repetible. Uso: python -X utf8 genera_paginas.py"""
import json,re,pathlib,html
R=pathlib.Path(__file__).parent; G=json.loads((R/'guiones.json').read_text(encoding='utf8'))
# En el guion las cifras van en letra, para la voz. En pantalla se leen mejor en número.
ES={'ochocientos cincuenta':'850','setecientos cincuenta y seis':'756','año novecientos':'año 900','año mil quinientos,':'año 1500,','año mil cambió':'año 1000 cambió','mil setenta y uno':'1071','mil cuatrocientos tres':'1403','mil quinientos cuarenta y nueve':'1549','mil quinientos ochenta y ocho':'1588','mil quinientos noventa y dos':'1592','mil seiscientos doce':'1612','mil seiscientos veinticinco':'1625','mil seiscientos veintiséis':'1626','mil seiscientos treinta y ocho':'1638','mil seiscientos cuarenta':'1640','mil setecientos cuatro':'1704','mil setecientos 756':'1756','mil setecientos cincuenta y seis':'1756','mil ochocientos treinta y cinco':'1835','mil ochocientos cuarenta y nueve':'1849','en mil ochocientos,':'en 1800,','mil novecientos veinte':'1920','dos mil diez':'2010','cuarenta y cuatro mil ducados':'44.000 ducados','Felipe Segundo':'Felipe II','siglo catorce':'siglo XIV','principios del quince':'principios del XV','siglo dieciséis':'siglo XVI','siglo diecisiete':'siglo XVII','prerománico':'prerrománico','conocen como el Monasterio':'conocen como el Monisterio','rural de Ajo, desde':'rural de Ajo desde'}
EN={'eight hundred and fifty':'850','year nine hundred':'year 900','year one thousand':'year 1000','year fifteen hundred':'year 1500','ten seventy-one':'1071','fourteen oh three':'1403','fifteen forty-nine':'1549','fifteen eighty-eight':'1588','fifteen ninety-two':'1592','sixteen twelve':'1612','sixteen twenty-five':'1625','sixteen twenty-six':'1626','sixteen thirty-eight':'1638','sixteen forty':'1640','seventeen oh four':'1704','seventeen fifty-six':'1756','eighteen thirty-five':'1835','eighteen forty-nine':'1849','in eighteen hundred,':'in 1800,','nineteen twenty':'1920','twenty ten':'2010','forty-four thousand ducats':'44,000 ducats','Philip the Second':'Philip II','San Vicente Martyr':'San Vicente Mártir','spiraling':'spiralling','still call it the Monasterio':'still call it the Monisterio'}
# Frases con las que empieza párrafo en los guiones que van seguidos
CORTES={'es':['El edificio que ves es posterior','Si la encuentras abierta, entra. Las tres','Antes de seguir tu camino, acércate','La fábrica original','Pero fíjate especialmente','Antes de continuar tu paseo, detente un momento y observa cómo','Esta ermita está dedicada','Antes de continuar tu camino','El edificio que ves es, posiblemente','Dentro, en lugar','El hospital perdió','Antes de irte, busca otra vez','Empieza por abajo','El apellido Camino lo','Antes de continuar tu recorrido','Fíjate primero en la forma','Y ahora, la portada','Los Cubillas descendían','No confundas','Antes de continuar tu paseo, detente en el arco','El más antiguo es la torre','Ahora fíjate en la portalada','Delante de la portalada','Antes de seguir, busca el escudo vacío'],
'en':['The building you see today came later','If you find it open, step inside. The nave','Before you move on, walk up to the base','The original building, raised','But take a closer look inside','Before you move on, pause for a moment and watch how the light','This hermitage is dedicated','Before you continue on your way','The building you see may date','Inside, instead of one nave','The hospital lost','Before you leave, look once more','Start at the bottom',"You'll find the name Camino",'Before you continue, look at the shield','Look first at its shape','And now, the gateway into','The Cubillas descended',"Don't confuse this house",'Before you continue your walk, stop at the arch','The older one is the tower','Now look at the gateway','In front of the gateway','Before you move on, find the blank shield']}
def pantalla(t,l):
    for a,b in sorted((ES if l=='es' else EN).items(),key=lambda x:-len(x[0])): t=t.replace(a,b)
    t=re.sub(r'/[^/\n]+/','Lurcía',t)
    P=[p.strip() for p in t.split('\n\n') if p.strip()]
    for c in CORTES[l]: P=[q.strip() for x in P for q in x.replace(' '+c,'\n\n'+c).split('\n\n')]
    return P
CSS='''  .texto{margin-top:26px}
  .texto h2{margin:0 0 .5em;font-size:1.15rem;line-height:1.3}
  .texto p{margin:0 0 1em;font-size:1.06rem;line-height:1.62}
'''
def pon(p,l):
    h=p.read_text(encoding='utf8'); k=p.stem
    h=re.sub(r'  \.texto\{.*?\n(?=  footer\{)','',h,flags=re.S); h=re.sub(r'\n  <section class="texto".*?</section>','',h,flags=re.S)
    assert h.count('  footer{padding')==1 and h.count('\n</div></main>')==1,p
    h=h.replace('  footer{padding',CSS+'  footer{padding')
    T='Texto de la audioguía' if l=='es' else 'Audio guide transcript'
    h=h.replace('\n</div></main>',f'\n  <section class="texto" aria-labelledby="texto">\n    <h2 id="texto">{T}</h2>\n'+''.join(f'    <p>{html.escape(x,quote=False)}</p>\n' for x in pantalla(G[k][l],l))+'  </section>\n</div></main>')
    p.write_text(h,encoding='utf8',newline='\n')
if __name__=='__main__':
    for l in ('es','en'):
        for k in G: pon(R/l/f'{k}.html',l)
    N=r'\b(mil|cientos|dieci\w+|veinti\w+|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)\b|\b(hundred|thousand|\w+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b'
    for k in G:
        for l in ('es','en'):
            t=' '.join(pantalla(G[k][l],l)); r=[t[max(0,m.start()-25):m.end()+15] for m in re.finditer(N,t)]; print(k,l,len(pantalla(G[k][l],l)),'párrafos',r)
