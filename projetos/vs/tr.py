import json
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
import numpy as np
segs,_=m.transcribe(np.fromfile("narr.raw",dtype=np.float32),language="pt",word_timestamps=True)
out=[(w.word.strip(),round(w.start,2),round(w.end,2)) for s in segs for w in s.words]
json.dump(out,open("words.json","w",encoding="utf8"),ensure_ascii=False)
print(out)
