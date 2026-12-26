import sys,time,base64,io
from playwright.sync_api import sync_playwright
import numpy as np
from PIL import Image
# render.py out.png W H aa ox oy zoom seed
out,W,H,aa,ox,oy,zm,seed,day=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),*map(float,sys.argv[5:10])
fs=open("peak.frag",encoding="utf-8").read()
JS="""async([fs,W,H,aa,ox,oy,zm,seed,day])=>{const cv=new OffscreenCanvas(W,H),gl=cv.getContext('webgl2',{antialias:false,preserveDrawingBuffer:true,premultipliedAlpha:false});
const di=gl.getExtension('WEBGL_debug_renderer_info');const gpu=di?gl.getParameter(di.UNMASKED_RENDERER_WEBGL):'?';
const mk=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(x);return x};
const p=gl.createProgram();gl.attachShader(p,mk(gl.VERTEX_SHADER,'#version 300 es\\nvoid main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0,1);}'));gl.attachShader(p,mk(gl.FRAGMENT_SHADER,fs));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw gl.getProgramInfoLog(p);gl.useProgram(p);
const U=n=>gl.getUniformLocation(p,n);gl.viewport(0,0,W,H);gl.uniform2f(U('R'),W,H);gl.uniform4f(U('V'),ox,oy,zm,1);gl.uniform1f(U('SEED'),seed);gl.uniform1f(U('DAY'),day);
const acc=new Float32Array(W*H*4),px=new Uint8Array(W*H*4),T=160;gl.enable(gl.SCISSOR_TEST);
for(let k=0;k<aa*aa;k++){gl.uniform2f(U('J'),((k%aa)+.5)/aa-.5,(Math.floor(k/aa)+.5)/aa-.5);
 for(let y=0;y<H;y+=T)for(let x=0;x<W;x+=T){gl.scissor(x,y,T,T);gl.drawArrays(gl.TRIANGLES,0,3);gl.finish();if(x%(T*4)==0)await new Promise(r=>setTimeout(r,0));}
 gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,px);for(let i=0;i<px.length;i+=4){const a=px[i+3]/255;acc[i]+=px[i]*a;acc[i+1]+=px[i+1]*a;acc[i+2]+=px[i+2]*a;acc[i+3]+=a;}}
const n=aa*aa,res=new Uint8Array(W*H*4);for(let i=0;i<acc.length;i+=4){const a=acc[i+3];if(a>0){res[i]=acc[i]/a;res[i+1]=acc[i+1]/a;res[i+2]=acc[i+2]/a;res[i+3]=a/n*255;}}
let s='';for(let i=0;i<res.length;i+=32768)s+=String.fromCharCode.apply(null,res.subarray(i,i+32768));return [gpu,btoa(s)]}"""
t=time.time()
with sync_playwright() as p:
    br=p.chromium.launch(channel="chrome",args=["--use-angle=d3d11","--ignore-gpu-blocklist","--enable-gpu"]); g=br.new_page(); g.set_default_timeout(560000)
    gpu,b=g.evaluate(JS,[fs,W,H,aa,ox,oy,zm,seed,day]); br.close()
a=np.frombuffer(base64.b64decode(b),np.uint8).reshape(H,W,4)[::-1]; im=Image.fromarray(a.copy(),"RGBA"); im.save(out)
bg=Image.new("RGBA",im.size,(38,44,50,255) if day<.5 else (222,231,238,255)); bg.alpha_composite(im); bg.convert("RGB").save(out.replace(".png","_v.jpg"),quality=90); print(gpu[:70],round(time.time()-t,1),"s")
