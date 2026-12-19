import numpy as np, soundfile as sf, json
sr=48000; d=json.load(open('durs.json')); T=sum(d)+1.4; n=int(T*sr); t=np.arange(n)/sr
out=np.zeros(n)
bpm=118; beat=60/bpm
def env(x,a,dec): return np.where(x<0,0,np.minimum(x/a,1)*np.exp(-np.maximum(x,0)/dec))
# kick + hat pattern
for k in range(int(T/beat)+1):
    t0=k*beat; i=int(t0*sr); m=min(n-i,int(0.4*sr)); x=np.arange(m)/sr
    out[i:i+m]+=0.5*np.sin(2*np.pi*(55+90*np.exp(-x*30))*x)*np.exp(-x*9)
    j=int((t0+beat/2)*sr)
    if j<n:
        m2=min(n-j,int(0.06*sr)); out[j:j+m2]+=0.12*np.random.randn(m2)*np.exp(-np.arange(m2)/sr*60)
# bass pluck progression
notes=[55,55,65.4,49]
for k in range(int(T/(beat*2))+1):
    t0=k*beat*2; i=int(t0*sr); m=min(n-i,int(beat*2*sr)); x=np.arange(m)/sr
    f=notes[(k//2)%4]
    out[i:i+m]+=0.22*np.sign(np.sin(2*np.pi*f*x))*np.exp(-x*5)
out*=0.35
# sfx: news sting at 0, splash at 1.4, alarm before line1 end, rumble at coffee
def add(at,sig):
    i=int(at*sr); m=min(n-i,len(sig)); out[i:i+m]+=sig[:m]
x=np.arange(int(0.9*sr))/sr
add(0.0,0.35*(np.sin(2*np.pi*523*x)+np.sin(2*np.pi*659*x)+np.sin(2*np.pi*784*x))*np.exp(-x*4))
x=np.arange(int(0.6*sr))/sr
add(1.35,0.5*np.random.randn(len(x))*np.exp(-x*7)*np.sin(2*np.pi*3*x+0.3)**2)
x=np.arange(int(1.2*sr))/sr
add(d[0]+d[1]-1.25,0.25*np.sign(np.sin(2*np.pi*(700+300*np.sign(np.sin(2*np.pi*4*x)))*x))*np.exp(-x*1.5))
s5=sum(d[:5])+2.4; x=np.arange(int(3.4*sr))/sr
rum=np.convolve(np.random.randn(len(x)),np.ones(200)/200,'same')
add(s5,1.8*rum*np.minimum(x/1.5,1))
fade=np.ones(n); fade[-int(0.8*sr):]=np.linspace(1,0,int(0.8*sr))
sf.write('music.wav',(out*fade).astype(np.float32),sr)
