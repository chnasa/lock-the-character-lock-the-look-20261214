"""Lock the Character, Lock the Look: writes one reusable AI video formula."""
import os

ENTRY = """LOCK-LOOK Pippa, fox-eared archivist (original): swap [slots], never redesign.
1 LOCK ref sheet front/3-4/profile, 6 expressions, 4 poses. Anchors exact: 'amber bob, notched left ear, teal round glasses, cream sweater, rust scarf, 3-head chibi, flat cel, #E8A33D/#146B66'. Reject missing notch+glasses+scarf.
2 SHOT '[anchors]+[action]+[lens/move]+[set/light]+[style] --neg extra fingers,new outfit,morph,text' 5s,24fps,16:9.
3 HOLD seed 4217+shot#, ref .8, LoRA/adapter .75 if supported; lock wardrobe/props/set; open on last frame, match eyeline+direction, cut on action.
4 VOICE profile 'warm alto,150wpm'; record first, animate to audio; visemes on vowels, lips shut m/b/p. LUFS dialogue -16, music -24 duck -6, ambience -32; SFX on contact.
5 FINISH 720p>edit>upscale 2x, interpolate 24fps, deflicker, fix hands/eyes, grain .15; H.264 1080p 12Mbps, AAC 320k, +.srt.
6 FIX drift>ref .9,less motion; outfit>restate hex+neg; lips>shift 80ms; flicker>lock seed; voice>reuse profile, never re-roll."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
