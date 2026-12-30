"""Tempo de cada palavra: python guerra/tempos.py i  (voz/0i.mp3 -> voz/0i.json, um item por palavra do roteiro, com o paragrafo)."""
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/..'];os.chdir(D)
import falas
from texto import B
for i in map(int,sys.argv[1:]):
    n=f'voz/{i:02d}';falas.alinha(n,[(n,p) for p in B[i][1].split('\n\n')])
