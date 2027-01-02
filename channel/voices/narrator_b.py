# narrator B (the owner chose him) reads the story; his untouched first recording is the reference (lossless)
import sys,time,json,torch,soundfile as sf,os,subprocess,difflib,re
from qwen_tts import Qwen3TTSModel
T0='/tmp/claude-0/s/810848669003/scratchpad/'; R='/home/user/ahmad-bima/'; os.chdir(T0+'vx'); torch.set_num_threads(4)
REF="This kid took on four outlaws with one bullet... and he MISSED! You see, it's four grown men against one little boy. And his only bullet just flew past the boss's hat! So he checks his gun. Empty! He checks his pocket... a lollipop?"
P={'e':"So the boss walks up, nice and slow, and puts his gun right on the kid's nose!",
 'f':"And the boss isn't stupid. So all four of them... step back!",
 'g':"Now, why would a kid with no bullets start licking a lollipop? Well, he never aimed at the boss. He aimed at one rusty bolt. And that bolt was holding up the water tower!",
 'h':"It falls. It rolls. And it comes down the street like a rolling pin!",
 'w':"Four outlaws! ... Three! ... Two!",
 'i':"And the boss? He runs into the strongest house in town. He locks the door, and throws the key out of the window!",
 'j':"The kid looks up at the sign. Jail! So he fills a glass with water, and goes to see the boss."}
m=Qwen3TTSModel.from_pretrained(T0+'m/Base',device_map='cpu',dtype=torch.float32,attn_implementation='sdpa'); p=m.create_voice_clone_prompt(ref_audio='m_hype2_5.wav',ref_text=REF); norm=lambda s: re.sub(r"[^a-z0-9' ]",' ',s.lower()).split()
for seed in (2,5):
    for k,x in P.items():
        t=time.time(); torch.manual_seed(seed); w,sr=m.generate_voice_clone(text=x,language='English',voice_clone_prompt=p); f=f'B_{k}{seed}.wav'; sf.write(f,w[0],sr)
        subprocess.run([R+'animation-skills/kit/.venv/bin/python',R+'animation-skills/kit/words.py',f],check=True,stdout=subprocess.DEVNULL); h=' '.join(a['w'] for a in json.load(open(f[:-4]+'.words.json')))
        print(k,seed,round(len(w[0])/sr,1),'s, words right',round(difflib.SequenceMatcher(None,norm(x),norm(h)).ratio()*100),'%, took',round(time.time()-t),h,flush=True)
