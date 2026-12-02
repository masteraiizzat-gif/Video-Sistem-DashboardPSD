import sys,json,torch,numpy as np,scipy.io.wavfile as w
from transformers import VitsModel, AutoTokenizer
S=sys.argv[1]; rate=float(sys.argv[2]); sc=json.load(open(f"{S}/tools/script.json"))
m=VitsModel.from_pretrained("facebook/mms-tts-zlm"); t=AutoTokenizer.from_pretrained("facebook/mms-tts-zlm")
m.speaking_rate=rate; m.noise_scale=0.55
sr=m.config.sampling_rate; meta=[]
for s in sc:
    for i,(disp,tts) in enumerate(s["lines"]):
        torch.manual_seed(7)
        with torch.no_grad(): y=m(**t(tts or disp,return_tensors="pt")).waveform[0].numpy()
        a=np.abs(y); idx=np.where(a>0.02)[0]; y=y[max(0,idx[0]-200):idx[-1]+800]; y=y/np.abs(y).max()*0.89
        fn=f"{S}/vo/{s['id']}_{i}.wav"; w.write(fn,sr,(y*32767).astype(np.int16))
        meta.append({"sec":s["id"],"i":i,"dur":round(len(y)/sr,3),"text":disp})
json.dump(meta,open(f"{S}/vo/meta.json","w"),ensure_ascii=False,indent=1)
tot={}
for x in meta: tot[x["sec"]]=tot.get(x["sec"],0)+x["dur"]
print({k:round(v,1) for k,v in tot.items()}, round(sum(tot.values()),1))
