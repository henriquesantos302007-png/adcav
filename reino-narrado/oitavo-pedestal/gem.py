import sys,json,base64,subprocess,os,re
def tts(txt,voz,out,modelo='gemini-3.8-flash-tts'):
    b={'contents':[{'parts':[{'text':txt}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'languageCode':'pt-BR','voiceConfig':{'prebuiltVoiceConfig':{'voiceName':voz}}}}}
    r=subprocess.run(['curl','-s','-m','100','-H','@.gkey','-H','Content-Type: application/json','-X','POST',f'https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent','-d','@-'],input=json.dumps(b),capture_output=True,text=True)
    d=json.loads(r.stdout)
    if 'error' in d: print(voz,'ERRO',d['error'].get('code'),d['error'].get('message','')[:400]);return 0
    p=[q['inlineData'] for q in d['candidates'][0]['content']['parts'] if 'inlineData' in q]
    a=b''.join(base64.b64decode(q['data']) for q in p);print(voz,p[0]['mimeType'],len(a),d.get('usageMetadata',{}).get('totalTokenCount'))
    open(out+'.raw','wb').write(a)
    wav=a[:4]==b'RIFF';subprocess.run(['ffmpeg','-v','error','-y']+([] if wav else ['-f','s16le','-ar','24000','-ac','1'])+['-i',out+'.raw',out]);return 1
if __name__=='__main__':
    T='Narre em português do Brasil, com voz grave, calma e misteriosa, como quem conta um segredo:\n\n'+'Sete heróis salvaram esta cidade. É o que todo mundo conta. Mas olha de novo pra praça. Conta os pedestais. São oito. O último está vazio. Sem estátua. Sem nome. E ninguém sabe dizer por quê.'
    tts(T,sys.argv[1],f'gs/t-{sys.argv[1]}.wav')
