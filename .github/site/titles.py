"""Renders the chiselled gold titles (Bona Nova Bold) used by the site: assets/titles/<id>-<lang>.webp. Needs: Pillow with raqm, numpy, opencv, and the font path."""
import sys,os,cv2,numpy as np
sys.path.insert(0,os.environ.get('LETTER','/home/user/kudsha-games/tools/lettering')); import letter
from PIL import Image,ImageDraw,ImageFont
T={ # id: (align, he, en, es)  | = line break, ~ prefix = ivory line
'h1':('c','~זו התורה שלנו.|בידיים שלכם.','~This is our Torah.|In your hands.','~Esta es nuestra Torá.|En sus manos.'),
'app':('s','פתאום|מבינים.','Suddenly,|it makes sense.','De pronto,|se entiende.'),
'tales':('s','סיפורי|מעשיות','Sippurei|Maasiyot','Sippurei|Maasiyot'),
'game':('s','אוספים,|לומדים,|משחקים.','Collect,|learn, play.','Coleccionar,|aprender,|jugar.'),
'cards':('s','לאסוף.|להכיר.|ללמוד.','Collect.|Discover.|Learn.','Coleccionar.|Conocer.|Aprender.'),
'box':('s','כל המשפחה|סביב|השולחן.','The family|around|the table.','La familia|en la|mesa.'),
'bricks':('s','לבנות|את הפסוק.','Build|the verse.','Construir|el versículo.'),
'pc':('s','להיכנס|לתוך הסיפור.','Step inside|the story.','Entrar|en la historia.'),
'rooms':('s','בית שלם|של לימוד.','A whole house|of learning.','Toda una casa|de estudio.'),
'day':('c','ביום|ובלילה.','By day,|by night.','De día|y de noche.'),
'series':('s','שלוש סדרות|חדשות.','Three|new series.','Tres series|nuevas.'),
'close':('c','מה שאין לו מקור,|לא נכנס.','What has no source|does not go in.','Lo que no tiene fuente,|no entra.'),
'h-today':('s','מה פותחים|היום','What to|open today','Qué abrir|hoy'),'h-who':('s','למי זה','Who it is for','Para quién es'),'h-film':('s','חצי דקה|על האפליקציה','Half a minute|about the app','Medio minuto|sobre la app'),
'p-torah':('s','אפליקציית|קודשא','The Kudsha|app','La app|Kudsha'),'p-heroes':('s','אפליקציית|המשחק','The game|app','La app|de juego'),
'p-games':('s','משחקי|מחשב','PC|games','Juegos|de PC'),'p-cards':('s','קלפי|קודשא','Kudsha|cards','Cartas|Kudsha'),'p-box':('s','משחקי|קופסה','Board|games','Juegos|de mesa'),'p-bricks':('s','Kudsha|Bricks','Kudsha|Bricks','Kudsha|Bricks')}
SZ=190
def mask(t,rtl):
    f=ImageFont.truetype(letter.FD%'700',SZ*2,layout_engine=ImageFont.Layout.RAQM); d='rtl' if rtl else 'ltr'; b=f.getbbox(t,direction=d); P=80
    im=Image.new('L',(b[2]-b[0]+2*P,int(SZ*3.1)+2*P)); ImageDraw.Draw(im).text((P-b[0],P),t,font=f,fill=255,direction=d); return np.array(im),f
letter.amask=lambda t,size,w,ss,pad: mask(t,letter.RTL)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','assets','titles'); os.makedirs(out,exist_ok=True)
for k,(al,*tr) in T.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    for lang,s in zip(('he','en','es'),tr):
        letter.RTL=any('א'<=c<='ת' for c in s); L=[]
        for ln in s.split('|'): iv=ln[0]=='~'; L.append(letter.engraved(ln.lstrip('~'),SZ,letter.IVORY if iv else letter.GOLD,shadow=.9))
        lh=int(SZ*1.12); W=max(x.shape[1] for x in L); H=lh*(len(L)-1)+L[0].shape[0]; cv=np.zeros((H,W,4),np.float32)
        for i,x in enumerate(L):
            w=x.shape[1]; cx=W/2 if al=='c' else (W-w/2 if lang=='he' else w/2); letter.put(cv,x,cx,i*lh)
        a=cv[:,:,3:4]/255; o=np.dstack([cv[:,:,:3]/np.maximum(a,1e-3),cv[:,:,3]]).clip(0,255).astype(np.uint8); ys=np.where(o[:,:,3].max(1)>6)[0]; xs=np.where(o[:,:,3].max(0)>6)[0]; o=o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
        Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)).save(f'{out}/{k}-{lang}.webp',quality=86,method=5)
