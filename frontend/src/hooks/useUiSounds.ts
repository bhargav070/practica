import { useCallback } from "react";
import { playUiSound, type UiSoundKind } from "@/lib/ui-sounds";

export function useUiSounds() {
  const click = useCallback(() => playUiSound("click"), []);
  const select = useCallback(() => playUiSound("select"), []);
  const toggle = useCallback(() => playUiSound("toggle"), []);
  const navigate = useCallback(() => playUiSound("navigate"), []);
  const play = useCallback((kind: UiSoundKind) => playUiSound(kind), []);

  return { click, select, toggle, navigate, play };
}
