import cv2,numpy as np
a=cv2.imread('q_2.png').astype(np.float32); o=a.copy(); Y=500
def patch(poly,dx,dy,f):
    global a
    m=np.zeros(a.shape[:2],np.float32); cv2.fillPoly(m,[np.array([(x,y+Y) for x,y in poly],np.int32)],1.)
    m=cv2.GaussianBlur(m,(0,0),f)[...,None]; s=np.roll(o,(-dy,-dx),(0,1)); a=a*(1-m)+s*m
patch([(612,600),(945,600),(905,690),(868,770),(858,850),(705,850),(700,770),(665,690)],-285,-235,7)
patch([(545,530),(640,498),(780,488),(920,500),(990,545),(985,600),(930,640),(790,665),(650,650),(575,605)],-60,-265,9)
cv2.imwrite('q_2b.png',a); cv2.imwrite('z5.png',a[850:1700,250:1250])
