from PIL import Image
import numpy as np, json, sys
im=Image.open('system_model.png').convert('RGB'); a=np.asarray(im).astype(int)
R={'do':(140,40,320,240),'au':(140,400,320,610),'ar':(140,760,320,970),
 'vps':(690,775,876,978),'rc':(1196,760,1410,985),
 'blk':(860,62,1045,258),
 'mt':(790,346,980,510),'ch':(1060,345,1260,512),'rli':(1345,350,1535,512),'rai':(1635,350,1820,512)}
B={}
for k,(x0,y0,x1,y1) in R.items():
    nonw=(a[y0:y1,x0:x1].min(axis=2)<235); ys,xs=np.where(nonw)
    bx0,by0,bx1,by1=int(xs.min()+x0),int(ys.min()+y0),int(xs.max()+x0+1),int(ys.max()+y0+1)
    print(k,(bx0,by0,bx1,by1),'touch',bx0==x0,by0==y0,bx1==x1,by1==y1)
    p=2; box=(bx0-p,by0-p,bx1+p,by1+p); B[k]=box
    rgb=np.asarray(im.crop(box)).astype(float); alpha=255-rgb.min(axis=2)
    al=alpha/255; al[al==0]=1
    out=np.zeros(rgb.shape[:2]+(4,)); out[...,:3]=np.clip((rgb-255*(1-al[...,None]))/al[...,None],0,255); out[...,3]=alpha
    Image.fromarray(out.astype('uint8'),'RGBA').save(f'icons/{k}.png')
json.dump(B,open('icons/boxes.json','w'))
# contact sheet on gray to check alpha
sheet=Image.new('RGBA',(1400,260),(200,205,215,255)); x=5
for k in R:
    ic=Image.open(f'icons/{k}.png'); sheet.alpha_composite(ic,(x,5)); x+=ic.width+8
sheet.save('../sheet.png')
