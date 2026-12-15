"""Record system audio (WASAPI loopback) and describe the sound events in it.

Usage (venv at C:/Users/Atomi/Tools/audio-venv):
  python audio_probe.py record OUT.wav SECONDS
  python audio_probe.py analyze IN.wav [--json]

The analysis splits the recording into events (onsets above the noise floor) and
reports, for each event: start time, duration, peak loudness (dBFS), dominant
pitch (Hz and note name), spectral centroid ("brightness") and attack time.
This is what lets research notes say *what* a game's pickup sound is (short,
bright, high, rising) instead of guessing it from the screen.
"""
import sys, json, math
import numpy as np

SR = 48000

def record(path, seconds):
    import soundcard as sc
    from scipy.io import wavfile
    spk = sc.default_speaker()
    mic = sc.get_microphone(id=str(spk.name), include_loopback=True)
    with mic.recorder(samplerate=SR) as r:
        data = r.record(numframes=int(SR * seconds))
    mono = data.mean(axis=1) if data.ndim > 1 else data
    wavfile.write(path, SR, (np.clip(mono, -1, 1) * 32767).astype(np.int16))
    print(f"recorded {seconds}s -> {path} peak={np.abs(mono).max():.3f}")

NOTES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def note(f):
    if f <= 0: return '-'
    n = round(12 * math.log2(f / 440.0)) + 69
    return f"{NOTES[n % 12]}{n // 12 - 1}"

def analyze(path, as_json=False):
    from scipy.io import wavfile
    sr, x = wavfile.read(path)
    x = x.astype(np.float32)
    if x.ndim > 1: x = x.mean(axis=1)
    x /= 32768.0
    hop = int(sr * 0.01)  # 10 ms frames
    n = len(x) // hop
    frames = x[:n * hop].reshape(n, hop)
    rms = np.sqrt((frames ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    floor = np.percentile(db, 20)
    # spectral flux onset detection
    win = 2048
    spec_prev = None
    flux = np.zeros(n)
    for i in range(n):
        s = i * hop
        seg = x[s:s + win]
        if len(seg) < win: seg = np.pad(seg, (0, win - len(seg)))
        sp = np.abs(np.fft.rfft(seg * np.hanning(win)))
        if spec_prev is not None:
            flux[i] = np.maximum(sp - spec_prev, 0).sum()
        spec_prev = sp
    thr = np.median(flux) + 3 * np.std(flux)
    onsets = []
    last = -100
    for i in range(1, n - 1):
        if flux[i] > thr and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1] and db[i] > floor + 6 and i - last > 8:
            onsets.append(i); last = i
    events = []
    for k, i in enumerate(onsets):
        end_lim = onsets[k + 1] if k + 1 < len(onsets) else n
        peak_i = i + int(np.argmax(db[i:min(i + 30, end_lim)]))
        peak = db[peak_i]
        j = peak_i
        while j < end_lim - 1 and db[j] > peak - 20: j += 1
        seg = x[i * hop:j * hop]
        if len(seg) < 256: continue
        sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
        fr = np.fft.rfftfreq(len(seg), 1 / sr)
        band = (fr > 60) & (fr < 8000)
        f0 = float(fr[band][np.argmax(sp[band])])
        cen = float((fr * sp).sum() / (sp.sum() + 1e-9))
        # pitch movement: dominant freq first half vs second half
        h = len(seg) // 2
        def dom(s):
            if len(s) < 256: return 0.0
            p = np.abs(np.fft.rfft(s * np.hanning(len(s)))); f = np.fft.rfftfreq(len(s), 1 / sr)
            b = (f > 60) & (f < 8000); return float(f[b][np.argmax(p[b])])
        a, b2 = dom(seg[:h]), dom(seg[h:])
        glide = 'rising' if b2 > a * 1.06 else ('falling' if b2 < a / 1.06 else 'steady')
        events.append(dict(t=round(i * hop / sr, 2), dur_ms=int((j - i) * 10), peak_dbfs=round(float(peak), 1),
                           attack_ms=int((peak_i - i) * 10), f0_hz=round(f0), note=note(f0),
                           brightness_hz=round(cen), glide=glide))
    summary = dict(file=path, seconds=round(len(x) / sr, 1), noise_floor_dbfs=round(float(floor), 1),
                   loudness_mean_dbfs=round(float(db.mean()), 1), events=len(events),
                   events_per_min=round(len(events) / (len(x) / sr / 60), 1))
    if as_json:
        print(json.dumps(dict(summary=summary, events=events), indent=1)); return
    print(summary)
    for e in events:
        print(f"{e['t']:7.2f}s  {e['dur_ms']:5d}ms  {e['peak_dbfs']:6.1f}dB  atk {e['attack_ms']:3d}ms  "
              f"{e['f0_hz']:5d}Hz {e['note']:4s} bright {e['brightness_hz']:5d}Hz {e['glide']}")

if __name__ == '__main__':
    if sys.argv[1] == 'record': record(sys.argv[2], float(sys.argv[3]))
    else: analyze(sys.argv[2], '--json' in sys.argv)
