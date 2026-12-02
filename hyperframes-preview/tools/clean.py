import subprocess,sys
S=sys.argv[1]
# (t0,t1,x,y,w,h) in cropped 1600x732 coordinates
R=[
 # dashboard (scrollTop 0): header mini stats, KPI values, chart summary, bar label, calendar labels
 (0,69.9,1020,158,430,36),(0,69.9,150,285,300,52),(0,69.9,482,285,290,52),(0,69.9,815,285,290,52),(0,69.9,1147,285,290,52),
 (0,69.9,150,482,420,28),(0,69.9,200,553,80,24),(0,69.9,1124,533,125,26),
 (11,14.6,780,440,330,200),
 # transaction table: customer name/phone/avatar, payment-method amounts, table footer totals
 (200.4,263,285,528,210,56),(200.4,263,1345,330,95,64),
 # gaji: card values and money columns
 (287.3,293.4,150,205,1290,50),(287.3,293.4,340,440,830,292),
 # tetapan: reset-PIN hint line
 (295.9,296.9,150,618,620,28),
]
fc=["[0:v]crop=1600:732:0:120,fps=30,format=yuv420p,split=%d[base]%s"%(len(R)+1,"".join(f"[s{i}]" for i in range(len(R))))]
last="base"
for i,(a,b,x,y,w,h) in enumerate(R):
    fc.append(f"[s{i}]crop={w}:{h}:{x}:{y},boxblur=luma_radius={min(14,min(w,h)//2-1)}:luma_power=4:chroma_radius={min(5,min(w,h)//4-1)}:chroma_power=2[b{i}]")
    fc.append(f"[{last}][b{i}]overlay={x}:{y}:enable='between(t,{a},{b})'[o{i}]")
    last=f"o{i}"
cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-i",f"{S}/src/raw.mp4","-filter_complex",";".join(fc),"-map",f"[{last}]","-an","-c:v","libx264","-crf","14","-preset","medium","-g","15","-pix_fmt","yuv420p",f"{S}/psd_clean.mp4"]
subprocess.run(cmd,check=True)
