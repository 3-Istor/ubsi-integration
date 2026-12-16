import sys, soundfile as sf
from faster_whisper import WhisperModel
a,sr=sf.read('out/audio16k.wav',dtype='float32')
m=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo",device="cpu",compute_type="int8",cpu_threads=2)
P="Cours d'urbanisation du SI. Programme commerce B2B. Lefebvre, Dalloz, Vidal. Salesforce, Zuora, Okta, Azure, Adobe Campaign, CDP, Talend, Kafka, Apigee, AWS, socle data, datalake, self care, customer care, customer success, upsell, cross-sell, campagnes d'appels sortants, ETI, SPA, PWA, référentiel client."
for s,e in [(0,22),(6*60+44,6*60+56),(12*60+58,13*60+12),(14*60+4,14*60+20),(14*60+50,15*60+2),(19*60,19*60+12),(26*60+15,26*60+40)]:
    segs,_=m.transcribe(a[int(s*sr):int(e*sr)],language="fr",beam_size=5,initial_prompt=P,condition_on_previous_text=False)
    print(f"[{s//60}:{s%60:02d}]"," ".join(x.text.strip() for x in segs),flush=True)
