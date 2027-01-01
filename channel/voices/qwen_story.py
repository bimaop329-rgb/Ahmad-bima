import sys,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
R=("London built a footbridge that couldn't handle feet! Thousands of people step on, and the whole bridge starts to swing. Left... right... left... right. "
 "People grab the rails. They waddle like penguins. Too crowded, thinks the engineer. So the next day, he lets fewer people on... and it swings again!")
C={'b':"So after just two days, they lock the whole bridge! All of London laughs, and calls it... the Wobbly Bridge!",
'c':"Is it the steel? The cables? He checks it all. Nothing is broken! So he sends a crowd back on. And this time... he watches their feet.",
'd':"Nobody is jumping. They're just walking. And it still swings! Then he sees it. The bridge tips a tiny bit. So everyone steps out, to not fall over. And all those feet push it even more!",
'e':"Like soup that's too full! You try to fix it, and it sloshes even more. So he adds giant shock absorbers. Then two thousand people walk on...",
'f':"Nothing. Not even the soup! And that's how you teach a bridge to handle feet."}
m=Qwen3TTSModel.from_pretrained('m/Base',device_map='cpu',dtype=torch.float32,attn_implementation='sdpa')
p=m.create_voice_clone_prompt(ref_audio='s/energy.wav',ref_text=R)      # our own made-up narrator, no real person
import os; os.makedirs('f',exist_ok=True)
for a in sys.argv[1:]:
    k,seed=a.split(':'); t=time.time(); torch.manual_seed(int(seed)); w,sr=m.generate_voice_clone(text=C[k],language='English',voice_clone_prompt=p)
    sf.write(f'f/{k}{seed}.wav',w[0],sr); print(a,round(len(w[0])/sr,1),round(time.time()-t),flush=True)
