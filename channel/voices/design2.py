import sys,time,torch,soundfile as sf,os
from qwen_tts import Qwen3TTSModel
T0='/tmp/claude-0/s/810848669003/scratchpad/'; kind=sys.argv[1]; torch.set_num_threads(4); os.chdir(T0+'vx')
T="This kid took on four outlaws with one bullet... and he MISSED! You see, it's four grown men against one little boy. And his only bullet just flew past the boss's hat! So he checks his gun. Empty! He checks his pocket... a lollipop?"
D="Natural real young American man, close to a good studio microphone, crisp bright consonants, full warm low end, dry room, no echo. "
J={'CustomVoice':[
 ('a_smile',T,'Aiden',"Big smile in the voice, excited and amused. Fast quick-fire storytelling to a best friend, strong ups and downs, almost laughs at the surprise words."),
 ('a_drama',T,'Aiden',"Dramatic and playful. Tense and quick at first, hushed just before the surprise, then bursts out with disbelief on the surprise word. Very expressive."),
 ('a_fast',T,'Aiden',"Speak very fast with high energy, loud, clear and confident, every sentence drives to the next one.")],
'VoiceDesign':[
 ('m_mix',T,D+"About twenty-four, warm medium-low voice with a lot of energy. Viral animated story narrator: fast, excited, amused, big expressive ups and downs, disbelief at the surprises, deadpan on the funny words. Not an announcer."),
 ('m_hype2',T,D+"About twenty-two, youthful lively voice. Very fast and excited animated story narrator, big expressive ups and downs, laughing disbelief, suspense just before the surprise. Sounds like a real young creator, not an announcer.")]}[kind]
m=Qwen3TTSModel.from_pretrained(T0+'m/'+kind,device_map='cpu',dtype=torch.float32,attn_implementation='sdpa')
for seed in ((11,) if kind=='CustomVoice' else (5,11,21)):
    for j in J:
        t=time.time(); torch.manual_seed(seed); w,sr=m.generate_voice_design(text=j[1],language='English',instruct=j[2]) if kind=='VoiceDesign' else m.generate_custom_voice(text=j[1],language='English',speaker=j[2],instruct=j[3]); sf.write(f'{j[0]}_{seed}.wav',w[0],sr); print(j[0],seed,round(len(w[0])/sr,1),'s took',round(time.time()-t),flush=True)
