import sys,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4); kind=sys.argv[1]; T=("London built a footbridge that couldn't handle feet! Thousands of people step on, and the whole bridge starts to swing. Left... right... left... right. "
 "People grab the rails. They waddle like penguins. Too crowded, thinks the engineer. So the next day, he lets fewer people on... and it swings again!")
m=Qwen3TTSModel.from_pretrained('m/'+kind,device_map='cpu',dtype=torch.float32,attn_implementation='sdpa'); print('loaded',flush=True)
STY="Telling a friend an unbelievable true story: lively, warm and amused, natural conversational American English, building suspense, with real pauses before the surprising words. Say left and right slowly and easily. Not an announcer."
J={'CustomVoice':[('ryan','Ryan',STY),('aiden','Aiden',STY)],
'VoiceDesign':[('deep',None,"American man in his mid thirties with a deep, warm, slightly husky baritone voice, close to the microphone. Popular YouTube storyteller. Natural, conversational and expressive, with dry humour, varied rhythm, and real pauses before the surprising words. Not an announcer."),
('energy',None,"American man in his late twenties with a bright, confident, clear voice and a smile. Viral YouTube Shorts narrator telling a friend an unbelievable story: fast and energetic, big natural ups and downs, excited at the surprises, slowing down for suspense. Sounds like a real person, not an announcer.")]}[kind]
for n,sp,st in J:
    t=time.time(); torch.manual_seed(7)
    w,sr=m.generate_custom_voice(text=T,language='English',speaker=sp,instruct=st) if sp else m.generate_voice_design(text=T,language='English',instruct=st)
    sf.write(f's/{n}.wav',w[0],sr); print(n,len(w[0])/sr,'s took',time.time()-t,flush=True)
