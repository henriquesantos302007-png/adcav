"""Gera as 4 capas (1080x1920). Tudo o que importa fica entre y=240 e y=1680 (recorte 3:4 da grelha)."""
import cairo
from desenho import *
def cam(c,z,cx=540,cy=960): c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy)
def c1(c): cam(c,1.12,540,900); biblioteca(c); pessoa(c,'davi',540,1640,1.3,'choque',1,'segura')
def c2(c): cam(c,1.05,540,930); corredor(c); pessoa(c,'lia',720,1640,1.2,'triste',1.2,'segura',-.3); pessoa(c,'davi',250,1700,1.2,'choque',1,'baixo',1); c.translate(-90,0); frente_estante(c)
def c3(c): cam(c,1.0,540,960); rua(c); bus(c,500,1440,1.0,1,'triste'); pessoa(c,'davi',235,1690,1.1,'choque',1,'corre',1,anda=.9,molhado=1)
def c4(c):
    cam(c,1.0,540,960); rua(c,('d9694f','f3b567')); pessoa(c,'davi',300,1640,1.12,'feliz',1,'segura',1); pessoa(c,'lia',780,1640,1.07,'feliz',1,'baixo',-1,vira=-1)
for i,(f,p,t) in enumerate(((c1,'PARTE 1','O bilhete'),(c2,'PARTE 2','A resposta'),(c3,'PARTE 3','A cadeira vazia'),(c4,'FINAL','A carta'),(c3,'PARTE 3','Sem assinatura')),1):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.save(); f(c); c.restore()
    if f is c3: chuva(c,1,170,.45)
    for y0,y1,a0,a1 in((0,760,.85,0),(1250,1920,0,.9)):
        g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,.06,.04,.13,a0); g.add_color_stop_rgba(1,.06,.04,.13,a1); c.set_source(g); c.rectangle(0,y0,W,y1-y0); c.fill()
    rr(c,350,300,380,92,46); fs(c,hx('ffd166'),0); texto(c,p,540,364,52,hx('2b2438'),'PopB800')
    texto(c,t,540,535,124 if len(t)<12 else 108,(1,.97,.9),'Special Elite',cont=22)
    texto(c,'@citando._frases_',540,1620,44,(1,.97,.9),'Special Elite',cont=10)
    s.write_to_png(f'../capa-{"3b" if i==5 else i}.png')
