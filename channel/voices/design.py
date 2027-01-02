import sys,time,torch,soundfile as sf,os
from qwen_tts import Qwen3TTSModel
T0='/tmp/claude-0/s/810848669003/scratchpad/'; kind=sys.argv[1]; torch.set_num_threads(4); os.chdir(T0+'vx')
T=("This kid took on four outlaws with one bullet, and he missed! You see, it's four grown men against one little boy. And his only bullet just flew past the boss's hat! "
   "So he checks his gun. Empty! He checks his pocket. A lollipop.")
D="American man, natural real voice, close to a good studio microphone, crisp, clear and bright consonants, dry room, no echo. "
J={'VoiceDesign':[
 ('n_cool',T,D+"About twenty-five, medium-low smooth voice. Viral YouTube Shorts storyteller. Talks fast, relaxed and cheeky, like telling his best friend a crazy story; quick flowing sentences, playful smirk, punches the surprise words, voice falls at the end of sentences. Not an announcer, no shouting."),
 ('n_deep',T,D+"About thirty-five, deep warm chesty baritone with a little gravel. Western storyteller with dry humour. Talks at a quick steady pace, confident, tense, lets the funny words land. Not an announcer, no shouting."),
 ('n_hype',T,D+"About twenty-two, youthful, lively tenor-baritone. Very fast and excited animated story narrator, big expressive ups and downs, laughing disbelief, suspense. Sounds like a real young creator, not an announcer."),
 ('c_boss',"What was that? Any last words? Ha! You can't get me now! But... but you missed!","Huge cartoon western outlaw boss, man of fifty, very deep, rough, gravelly, growling voice, southern drawl, mean and proud, a bit stupid. Comic acting. Close microphone, no echo."),
 ('c_rose',"Your knees, boss.","Dry, bored, deadpan woman of thirty, low cool voice, southern drawl, unimpressed. Close microphone, no echo."),
 ('c_kid',"Yeah. Don't step back. Did I? Oops!","Small cartoon cowboy boy, about eight years old, high, light, cheeky little-boy voice, calm and cool, innocent and mischievous. Close microphone, no echo.")],
'CustomVoice':[
 ('c_boss2',"What was that? Any last words? Ha! You can't get me now! But... but you missed!",'Uncle_Fu',"A huge mean cowboy outlaw boss: very deep, rough, growling, loud and proud, comic."),
 ('n_ryan',T,'Ryan',"Fast, cheeky and lively, like telling a best friend a crazy funny story. Quick flowing sentences, punch the surprise words, natural, not an announcer."),
 ('n_aiden',T,'Aiden',"Fast, cheeky and lively, like telling a best friend a crazy funny story. Quick flowing sentences, punch the surprise words, natural, not an announcer.")]}[kind]
m=Qwen3TTSModel.from_pretrained(T0+'m/'+kind,device_map='cpu',dtype=torch.float32,attn_implementation='sdpa'); print('loaded',flush=True)
for seed in (3,11):
    for j in J:
        t=time.time(); torch.manual_seed(seed)
        w,sr=m.generate_voice_design(text=j[1],language='English',instruct=j[2]) if kind=='VoiceDesign' else m.generate_custom_voice(text=j[1],language='English',speaker=j[2],instruct=j[3])
        sf.write(f'{j[0]}_{seed}.wav',w[0],sr); print(j[0],seed,round(len(w[0])/sr,1),'s took',round(time.time()-t),flush=True)
