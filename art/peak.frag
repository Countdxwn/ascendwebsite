#version 300 es
precision highp float; precision highp int;
uniform vec2 R; uniform vec2 J; uniform vec4 V; // V: x offset, y offset, zoom, aspect fix
uniform float SEED; uniform float DAY;
out vec4 o;
uint hu(uvec2 q){q=1103515245U*((q>>1U)^(q.yx));uint n=1103515245U*((q.x)^(q.y>>3U));return n;}
float h2(ivec2 p){return float(hu(uvec2(p+ivec2(20000+int(SEED)*37))))/4294967295.0;}
vec3 nd(vec2 x){ivec2 i=ivec2(floor(x));vec2 f=fract(x),u=f*f*f*(f*(f*6.-15.)+10.),du=30.*f*f*(f*(f-2.)+1.);
 float a=h2(i),b=h2(i+ivec2(1,0)),c=h2(i+ivec2(0,1)),d=h2(i+ivec2(1,1));
 return vec3(a+(b-a)*u.x+(c-a)*u.y+(a-b-c+d)*u.x*u.y,du*(vec2(b-a,c-a)+(a-b-c+d)*u.yx));}
const mat2 M=mat2(.8,-.6,.6,.8);
float ridged(vec2 p,int oct){float s=0.,a=.5,w=1.;vec2 d=vec2(0);
 for(int i=0;i<oct;i++){vec3 n=nd(p);float r=1.-abs(2.*n.x-1.);r*=r;d+=n.yz*a*.55;s+=a*r*w/(1.+.35*dot(d,d));w=clamp(r*1.6,0.,1.);a*=.5;p=M*p*2.03+17.3;}return s;}
float er(vec2 p,int oct){float s=0.,a=.5;vec2 d=vec2(0);
 for(int i=0;i<oct;i++){vec3 n=nd(p);d+=n.yz;s+=a*n.x/(1.+dot(d,d));a*=.5;p=M*p*2.02;}return s;}
float cone(vec2 p,vec2 c,float rad,float h,float pw){float r=length((p-c)/rad);return h*pow(max(0.,1.-r),pw);}
float H(vec2 p,int oct){
 vec2 w=vec2(nd(p*.33+3.1).x,nd(p*.33+9.7).x)-.5; vec2 q=p+w*1.05*smoothstep(0.,2.6,length(p));
 // the summit: a leaning pyramid with sharp aretes
 float an=atan(q.y,q.x+.0001),r=length(q);
 float ar=1.+.20*cos(3.*an+.55)+.09*cos(5.*an-1.2)+.05*cos(9.*an+2.);
 vec2 tq=q+(vec2(nd(p*1.3+31.).x,nd(p*1.3+47.).x)-.5)*.75*smoothstep(0.,.9,length(p)); float tr=sqrt(dot(tq*vec2(1.,.8),tq*vec2(1.,.8))+.006); float m=1.75*pow(max(0.,1.-r/(9.5*ar)),1.2)+4.05*pow(max(0.,1.-tr/(4.7*ar)),1.13);
 m=max(m,cone(q,vec2(-5.2,1.6),4.6,2.35,1.3)); m=max(m,cone(q,vec2(5.6,2.4),5.4,2.6,1.35));
 m=max(m,cone(q,vec2(-10.5,4.),6.2,2.7,1.2)); m=max(m,cone(q,vec2(11.5,5.),7.,3.1,1.25));
 float k=smoothstep(0.,3.6,m);
 float rd=ridged(q*.42+vec2(4.2,1.7),oct), e=er(q*.9+5.,oct);
 float top=smoothstep(2.2,5.2,m); return m*(.88+.20*rd*(1.-top))+rd*(.55+.50*k)*.80*(1.-.50*top)+e*(.35+.45*k)*(1.-.5*top)-.55;
}
vec3 nrm(vec2 p,float e,int oct){float h=H(p,oct);return normalize(vec3(h-H(p+vec2(e,0),oct),e,h-H(p+vec2(0,e),oct)));}
void main(){
 vec2 uv=((gl_FragCoord.xy+J)/R-.5)*vec2(R.x/R.y,1.)*V.z+V.xy;
 vec3 ro=vec3(-1.2,1.75,-19.),ta=vec3(0.,2.05,0.);
 vec3 f=normalize(ta-ro),r=normalize(cross(vec3(0,1,0),f)),u=cross(f,r); vec3 rd=normalize(uv.x*r+uv.y*u+3.1*f);
 ro.y=max(ro.y,H(ro.xz,6)+.55);
 float t=2.,h=0.,pt=2.; bool hit=false;
 for(int i=0;i<900;i++){vec3 p=ro+rd*t; if(p.y>6.5&&rd.y>0.)break; h=p.y-H(p.xz,11); if(h<.0006*t){hit=true;break;} pt=t; t+=max(h*.28,.0008*t); if(t>48.)break;}
 if(!hit){o=vec4(0);return;}
 for(int i=0;i<8;i++){float mt=.5*(pt+t);vec3 p=ro+rd*mt;if(p.y<H(p.xz,11))t=mt;else pt=mt;}
 vec3 p=ro+rd*t; vec3 n=nrm(p.xz,.0011*t,13), nb=nrm(p.xz,.06,8);
 vec3 L=normalize(mix(vec3(-.93,.20,-.42),vec3(-.86,.52,-.40),DAY));
 float sh=1.,st=.03; for(int i=0;i<140;i++){vec3 q=p+L*st;float d=q.y-H(q.xz,9);if(d<.0){sh=0.;break;}sh=min(sh,14.*d/st);st+=clamp(d*.45,.012,.35);if(q.y>6.)break;}
 sh=smoothstep(0.,1.,sh);
 float dn=nd(p.xz*5.).x*.6+nd(p.xz*17.).x*.4;
 float snow=smoothstep(.42,.60,n.y*.66+nb.y*.36+(dn-.5)*.20+(p.y-1.5)*.035);
 vec3 alb=mix(vec3(.115,.108,.105)*(.55+.9*dn),vec3(.86,.88,.92),snow);
 float ao=clamp(.35+.65*nb.y,0.,1.)*clamp(.45+.9*(n.y-.3),0.2,1.);
 float up=smoothstep(1.5,3.9,p.y+(nd(p.xz*.8).x-.5)*.9);
 up=mix(up,1.,DAY); float df=max(dot(n,L),0.)*sh;
 vec3 sun=mix(vec3(1.,.40,.30)*3.3,vec3(1.,.86,.74)*2.1,DAY)*mix(.0,1.,up);
 vec3 c=alb*(sun*df + mix(vec3(.075,.098,.125),vec3(.34,.44,.56),DAY)*ao*(.55+.45*n.y) + vec3(.34,.20,.17)*.13*max(dot(n,normalize(vec3(.2,.35,.9))),0.));
 c+=alb*vec3(1.,.42,.32)*.10*up*max(dot(nb,normalize(vec3(-.6,.4,-.7))),0.);
 // air between us and the ridges, and mist lying in the valleys
 float fog=1.-exp(-max(t-13.,0.)*.026); float low=exp(-max(p.y-.15,0.)*1.7)*smoothstep(9.,22.,t);
 vec3 air=mix(vec3(.030,.040,.050),vec3(.15,.095,.088),smoothstep(17.,34.,t)*.55);
 air=mix(air,vec3(.80,.86,.91),DAY); c=mix(c,air,clamp(mix(fog*.85+low*.55,fog*1.5+low*.95+.06,DAY),0.,.97));
 c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14); c=pow(clamp(c,0.,1.),vec3(1./2.2));
 o=vec4(c,1.);
}
