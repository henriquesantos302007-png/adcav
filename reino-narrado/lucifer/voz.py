# Gera a narração com a voz Charon. A chave vem do proxy ou, em memória, da variável GKEY.
import sys,json,base64,os,urllib.request,urllib.error
L=[];c=[]
for l in open('/home/user/adcav/reino-narrado/voz/roteiros/lucifer.txt'):
    l=l.strip()
    if l.startswith('#'):c.append(len(L))
    elif l:L.append(l)
a,b=[(0,c[2]),(c[2],c[4]),(c[4],len(L))][int(sys.argv[1])]
h={'Content-Type':'application/json'}
if os.environ.get('GKEY'):h['x-goog-api-key']=os.environ['GKEY']
q=json.dumps({'contents':[{'parts':[{'text':'\n\n'.join(L[a:b])}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'languageCode':'pt-BR','voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Charon'}}}}}).encode()
try:d=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent',q,h),timeout=150))
except urllib.error.HTTPError as e:sys.exit(f'Erro {e.code}: {__import__('re').findall(r'(?:limit: [0-9]+|quotaId[^,]*|retry in [0-9.a-z]+)',e.read().decode())}')
p=[x['inlineData'] for x in d['candidates'][0]['content']['parts'] if 'inlineData' in x]
open(f'{sys.argv[2]}/b{sys.argv[1]}.wav','wb').write(base64.b64decode(p[0]['data']));print(a,b,p[0]['mimeType'])
