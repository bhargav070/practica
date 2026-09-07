export type UiSoundKind = "click" | "select" | "toggle" | "navigate";

const STORAGE_KEY = "practica_ui_sounds_enabled";

let audioCtx: AudioContext | null = null;
let unlocked = false;

export function isUiSoundsEnabled(): boolean {
  if (typeof window === "undefined") return false;
  return localStorage.getItem(STORAGE_KEY) !== "false";
}

export function setUiSoundsEnabled(enabled: boolean): void {
  if (typeof window === "undefined") return;
  localStorage.setItem(STORAGE_KEY, String(enabled));
}

function getAudioContext(): AudioContext | null {
  if (typeof window === "undefined" || !isUiSoundsEnabled()) return null;

  if (!audioCtx) {
    const Ctx = window.AudioContext || (window as Window & { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
    if (!Ctx) return null;
    audioCtx = new Ctx();
  }

  if (audioCtx.state === "suspended") {
    void audioCtx.resume();
  }

  return audioCtx;
}

export function unlockUiSounds(): void {
  if (unlocked) return;
  const ctx = getAudioContext();
  if (!ctx) return;
  unlocked = true;
  void ctx.resume();
}

function playTone(freq: number, durationSec: number, volume: number, type: OscillatorType = "sine", delaySec = 0) {
  const ctx = getAudioContext();
  if (!ctx) return;

  const start = ctx.currentTime + delaySec;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();

  osc.type = type;
  osc.frequency.setValueAtTime(freq, start);
  gain.gain.setValueAtTime(volume, start);
  gain.gain.exponentialRampToValueAtTime(0.001, start + durationSec);

  osc.connect(gain);
  gain.connect(ctx.destination);
  osc.start(start);
  osc.stop(start + durationSec + 0.01);
}

export function playUiSound(kind: UiSoundKind): void {
  unlockUiSounds();

  switch (kind) {
    case "click":
      playTone(920, 0.035, 0.06);
      break;
    case "select":
      playTone(700, 0.04, 0.09, "triangle");
      playTone(1040, 0.03, 0.05, "sine", 0.02);
      break;
    case "toggle":
      playTone(560, 0.04, 0.07, "sine");
      break;
    case "navigate":
      playTone(780, 0.03, 0.06);
      break;
    default:
      break;
  }
}

if (typeof window !== "undefined") {
  window.addEventListener(
    "pointerdown",
    () => {
      unlockUiSounds();
    },
    { once: true, passive: true }
  );
}
