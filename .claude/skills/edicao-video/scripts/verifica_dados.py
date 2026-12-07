import cv2, re, sys
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
cap=cv2.VideoCapture(sys.argv[1]); fps=cap.get(5); i=0; step=int(sys.argv[2])
pat=re.compile(r'@|hotmail|gmail|CPF_E_TELEFONE|SOBRENOME|CONTA|nu ?pag|EMAIL2|EMAIL_DA_PESSOA',re.I)
hits=[]
while True:
    ok=cap.grab()
    if not ok: break
    if i%step==0:
        ok,f=cap.retrieve(); t=i/fps
        res,_=ocr(f)
        for box,txt,conf in (res or []):
            if pat.search(txt): hits.append((round(t,2),txt,round(float(conf),2))); print(round(t,2),txt,round(float(conf),2),flush=True)
    i+=1
print('frames scanned',i//step,'hits',len(hits))
