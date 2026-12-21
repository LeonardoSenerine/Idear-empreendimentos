import sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
def filtro(src,dst,glow=0.0):
    im=Image.open(src).convert('RGB')
    a=np.asarray(im).astype(np.float32)/255
    lo=np.percentile(a,0.8); hi=np.percentile(a,99.6)
    a=np.clip((a-lo)/(hi-lo),0,1)
    # curva S (mais contraste nos médios)
    s=0.5-0.5*np.cos(np.pi*a); a=0.55*a+0.45*s
    # tom quente: realces dourados, sombras neutras com toque frio
    lum=a.mean(axis=2,keepdims=True)
    a=a*(1+np.array([0.06,0.015,-0.07])*lum)+np.array([-0.01,0.0,0.012])*(1-lum)
    # luz de fim de tarde vinda do alto (exteriores)
    if glow:
        h,w=a.shape[:2]; y=np.linspace(1,0,h)[:,None,None]
        a=a+glow*(y**2.2)*np.array([0.20,0.11,0.0])
    # saturação
    g=a.mean(axis=2,keepdims=True); a=g+(a-g)*1.14
    # vinheta
    h,w=a.shape[:2]; yy,xx=np.ogrid[:h,:w]
    r=np.sqrt(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)/1.414
    a=a*(1-0.22*np.clip((r-0.4)/0.6,0,1)**1.5)[...,None]
    out=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    out=out.filter(ImageFilter.UnsharpMask(radius=1.4,percent=70,threshold=2))
    out.save(dst,quality=95)
if __name__=='__main__': filtro(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 0)
