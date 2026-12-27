import cv2 as c, numpy as np,sys,os
f,w,cols,params=sys.argv[1:5]; w=int(w); cols=int(cols)
p=f+'.mp4'
cap=c.VideoCapture(p if os.path.exists(p) else p+'.part')
rate=cap.get(5)
ts=[]
for s in params.split(','):
 v=list(map(float,s.split(':')))
 ts.extend(np.arange(*v) if len(v)>1 else v)
h=round(w*9/16)
canvas=np.zeros(((len(ts)+cols-1)//cols*h,cols*w,3),np.uint8)
last=-999
for j,t in enumerate(ts):
 n=round(t*rate)
 if n-last>155 or n<=last:cap.set(1,n)
 else:
  for k in range(n-last-1):cap.grab()
 last=n
 ok,b=cap.read()
 if not ok: print('failed',t);break
 if len(sys.argv)>5:
  x,y,ww,hh=map(int,sys.argv[5].split(','))
  b=b[y:y+hh,x:x+ww]
 b=c.resize(b,(w,h),interpolation=c.INTER_AREA)
 c.putText(b,'%g'%t,(2,h-3),0,max(.33,w/930),(0,0,0),3)
 c.putText(b,'%g'%t,(2,h-3),0,max(.33,w/930),(255,255,255),1)
 y=j//cols*h;x=j%cols*w;canvas[y:y+h,x:x+w]=b
c.imwrite('sheet.jpg',canvas,[1,92])
