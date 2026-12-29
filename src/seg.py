import numpy as np
from scipy.io import wavfile
for k in 'abcdefgh':
    sr,x=wavfile.read(f'../voice/{k}.wav');x=x.astype(float)/32768
    if x.ndim>1:x=x.mean(1)
    h=sr//100;e=np.sqrt(np.convolve(x**2,np.ones(h*3)/(h*3),'same')[::h]);on=e>.006
    s=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+16].any():j+=1
            s.append((i/100,j/100));i=j
        i+=1
    print(k,sr,round(len(x)/sr,2),' '.join(f'{a:.2f}-{b:.2f}' for a,b in s))
