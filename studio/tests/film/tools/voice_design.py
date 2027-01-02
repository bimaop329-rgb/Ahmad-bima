import sys,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
T=("Your whole school is laughing at you, and not one of them knows what it does. Every laugh makes you stronger. So strong, that the floor breaks open. You fall, and you land in a place you have never seen. An arena. That was a mistake.")
B="Male, about thirty, American. Medium-low natural speaking voice around 115 hertz, close to the microphone, dry, clear and crisp. "
C=dict(
 a=B+"Calm deadpan storyteller talking to one friend at night. He runs quickly and smoothly through each sentence and lets his voice fall down at the end, with a little creak on the last word. Short sentences are slow and heavy. Lively melody, dry humour, suspense. Not an announcer, no shouting.",
 b=B+"Relaxed YouTube story narrator. Conversational, quick, quietly amused, every sentence starts higher and drops low at the end like a secret. Short pauses, then a dry serious short line. Youthful but deep enough, very human, not theatrical.",
 c="Male, twenty-eight, American. Natural baritone, slightly husky, intimate and clear. Mysterious late-night storyteller: quick flowing sentences, falling endings, understated tension, a touch of irony. Sounds like a real person thinking aloud, never like an advert.")
m=Qwen3TTSModel.from_pretrained('m/VoiceDesign',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa'); print('loaded',flush=True)
for n,seed in (('a',5),('b',5),('c',5),('a',21),('b',21)):
    t=time.time(); torch.manual_seed(seed); w,sr=m.generate_voice_design(text=T,language='English',instruct=C[n]); sf.write(f's/m_{n}{seed}.wav',w[0],sr); print(n,seed,round(len(w[0])/sr,1),'s took',round(time.time()-t),flush=True)
