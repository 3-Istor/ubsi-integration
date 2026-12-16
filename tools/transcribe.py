import sys, json, time
from faster_whisper import WhisperModel
model_name, wav, outp = sys.argv[1], sys.argv[2], sys.argv[3]
m = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=2)
t=time.time()
import soundfile as sf
audio,_=sf.read(wav,dtype='float32')
segs, info = m.transcribe(audio, language="fr", beam_size=5, vad_filter=True,
    vad_parameters=dict(min_silence_duration_ms=500), word_timestamps=True,
    condition_on_previous_text=True,
    initial_prompt="Cours UBSI intégration : middleware, MOM, ESB, ETL, API, CRM, ERP, patterns d'intégration, Kafka, RabbitMQ, publish/subscribe, point à point, idempotence.")
res=[]
with open(outp+".txt","w") as f:
    for s in segs:
        d=dict(start=s.start,end=s.end,text=s.text.strip(),avg_logprob=s.avg_logprob,no_speech=s.no_speech_prob,
               words=[dict(w=w.word,s=w.start,e=w.end,p=w.probability) for w in (s.words or [])])
        res.append(d)
        f.write(f"[{int(s.start//60):02d}:{s.start%60:05.2f}] {d['text']}\n"); f.flush()
        print(f"{s.end:.0f}/{info.duration:.0f}s elapsed {time.time()-t:.0f}s", flush=True)
json.dump(res, open(outp+".json","w"), ensure_ascii=False, indent=1)
print("DONE", time.time()-t)
