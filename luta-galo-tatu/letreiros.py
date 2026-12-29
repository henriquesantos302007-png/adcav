from PIL import Image,ImageDraw,ImageFont
import sys
for n,t,c,z in[('galo','GALO TROVÃO',(60,225,235),92),('tatu','TATU PEDREIRA',(255,165,70),82),('empate','EMPATE!',(255,215,60),150)]:
    im=Image.new('RGBA',(720,260));d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',z)
    while d.textlength(t,font=f)>600:z-=2;f=f.font_variant(size=z)
    d.text((366,137),t,font=f,anchor='mm',fill=(20,8,40),stroke_width=12,stroke_fill=(20,8,40));d.text((360,130),t,font=f,anchor='mm',fill=c,stroke_width=5,stroke_fill=(20,8,40))
    im.rotate(4,resample=Image.BICUBIC).save(f'{sys.argv[1]}/{n}.png')
