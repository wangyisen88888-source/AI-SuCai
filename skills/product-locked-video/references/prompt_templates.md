# Prompt Templates & Schemas (v2.2)

## 1. Stage 1A — Product Studio Normalization Prompt

Use with `gemini-nano-banana-3` (`image_size="2K"`, optional `background="transparent"`):

```text
Professional commercial e-commerce studio product photograph of the exact product from the reference image, isolated on a pure seamless white background (#FFFFFF) with soft diffused studio lighting and minimal natural ground contact shadow.
Preserve 100% of original details verbatim: exact component layout, proportions, material embossing, every single printed/calligraphy character unchanged, and all deliberate masking stickers preserved exactly in position and color.
Front-facing orthographic commercial catalog view, ultra-sharp focus, zero retouching of text or stickers, zero extra logos, watermarks, or props.
```

---

## 2. Stage 1B — Character Card JSON Schema, Downward Outpaint & 6-Panel Turnaround

### Character Card JSON (Build Before Generating Sheet)
```json
{
  "name": "character_id",
  "age": 38,
  "gender": "male",
  "body_proportions": "178cm, 70kg, lean well-proportioned 8-head build, broad shoulders, upright calm posture",
  "face": {
    "shape": "oval-square jawline, subtle cheekbones",
    "eyes": "dark brown almond eyes, natural double eyelids, calm gaze",
    "brows": "medium-thick natural dark brows",
    "nose": "straight bridge, proportional rounded tip",
    "mouth": "natural medium lips, neutral relaxed expression",
    "skin": "warm light-medium tone, visible pores, natural skin texture, light laugh lines, no airbrushing or retouching"
  },
  "hair": "short neat black side-parted hair with natural volume and clean tapered sides",
  "signature_detail": "matte silver minimalist wristwatch on left wrist",
  "wardrobe": [
    "tailored charcoal-black wool overcoat, unbranded",
    "crisp white stand-collar cotton shirt, unbranded",
    "dark charcoal tailored trousers",
    "clean black leather derby shoes"
  ],
  "never_change": [
    "exact facial bone structure and eye shape",
    "hairline and side-parted hairstyle",
    "natural unretouched skin texture",
    "unbranded wardrobe silhouette"
  ]
}
```

### 2B. PIL Canvas Downward Portrait Outpaint Guard (Prevents Big-Head Drift)
1. Place the approved frontal face/shoulders onto a `1752x2336` (3:4) `#E5E4E0` canvas with `target_w ≈ 62%` of canvas width (head ≈ 19.5% of total height).
2. Prompt:
```text
Seamlessly extend the portrait strictly downward from the existing face and shoulders on the neutral light-grey studio backdrop (#E5E4E0) to show a tall, lean 8-head-proportion [WARDROBE DESCRIPTION]. Keep the original head size, facial features, hairstyle, and neck proportions 100% locked and untouched. Even shadowless studio lighting, natural fabric drape, zero text or labels.
```

### 6-Panel Character Turnaround Reference Sheet Prompt (`2K`, `16:9` or `3:2`)
```text
Studio character turnaround reference sheet of the exact person from the reference photo(s), laid out in a clean 3-column by 2-row grid on a flat neutral light-grey studio background (#E5E5E5) with even soft shadowless studio lighting.
Top row: 3 full-body standing views at identical scale on the same horizontal ground line — front view, left side profile, back view, arms relaxed naturally at sides.
Bottom row: 3 head-and-shoulders close-up portraits — front view, three-quarter view, side profile, neutral calm expression.
Exact same person, exact facial features, natural skin texture with visible pores (no airbrushing), exact hair and unbranded wardrobe across all 6 panels.
STRICT NEGATIVE: Zero text, zero labels, zero arrows, zero grid borders or numbers, zero logos, zero watermarks.
```

### Mandatory Downstream Identity-Lock Guard (Append to Stage 2 Prompts Using Character Crops)
```text
Use the character reference images strictly for facial identity, hair, and wardrobe continuity. Do not copy the reference sheet layout, grid, labels, or grey studio backdrop. Single continuous cinematic scene, no grid, no split-screen, no picture-in-picture.
```

---

## 3. Stage 2 — Locked Keyframes, Aligned Start/End & 1:1 Character-Swap Templates

### 3A. Single-Beat Scene Keyframe (`9:16`, `2K`)
```text
9:16 vertical photorealistic cinematic still. [SCENE & LIGHTING].
Place the exact product from the product reference image at [EXACT LOCATION & MEDIUM-CLOSE FRAMING so all calligraphy/details stay razor sharp]. Preserve every character, embossing detail, proportion, and deliberate masking sticker 100% verbatim.
[CHARACTER ACTION / POSE using cropped character references if applicable, or rear-view/hands-only if faceless].
Natural film color grading, shallow depth of field keeping product crisp.
STRICT NEGATIVE: Zero license plates, zero brand logos, zero extra unreadable text, zero religious plaques/symbols, no distortion of product text or stickers.
```

### 3B. Pixel-Aligned End Frame (Pass Start Frame + Product Reference)
```text
Edit the provided Start Frame while keeping the EXACT same camera angle, lens focal length, horizon line, and architectural coordinates pixel-aligned.
[DESCRIBE ONLY WHAT TRANSFORMS: e.g., mount the exact product from the product reference onto the doorframe, warm golden sunlight breaks through, bustling crowd queuing naturally outside].
Preserve all product text, proportions, and deliberate masking stickers 100% verbatim. Keep unrequested background geometry unchanged.
```

### 3C. 1:1 Video Character-Swap Keyframe (Frontal / Co-Frame / Over-the-Shoulder)
Pass `[extracted_video_frame, character_turnaround, character_fullbody]`:
```text
Replace ONLY the [ORIGINAL SUBJECT DESCRIPTION, e.g., bearded older man in off-white shirt] in the first image with the person from the character reference images (exact facial features, hair, no beard, wearing [EXACT WARDROBE]).
Match the exact framing, camera angle, depth-of-field blur, lighting, and posture (replacing any character-specific gesture like beard-stroking with natural hand-clasping or relaxed arm posture).
Keep every other person, prop held in hand, background architecture/crowd, color grading, and candid live-action texture 100% unchanged.
```

---

## 4. Stage 3 — Direct Video Motion & Mandarin Dialogue Normalization

### 4A. 5-Part Video Motion Prompt Structure (<160 words)
Use for direct Gemini Video API execution (and only in Owner Mode for external platforms):

1. **Subject Lock**: Keep the product's exact calligraphy, deliberate masking stickers, embossing, and proportions 100% locked and undistorted. Keep character facial identity consistent with the start frame.
2. **Restrained Subject Motion**: Describe natural, physically plausible action (e.g., character turns smoothly, opens rear trunk, lifts gift boxes without clipping; or crowd walks steadily into the shop).
3. **Single Clean Camera Move**: Static tripod OR one slow, controlled camera move (e.g., slow 5% push-in or smooth 180° stationary orbit matching prior clip's exact end posture). Never combine fast pans + zooms.
4. **Environment & Audio Dynamics**: Put primary life into wind, rain droplets, morning mist, warm light rays, steam, and realistic ambient sound.
5. **Negative Guard**: No text warping, no sticker disappearance, no sudden face morphing, no license plates, no extra on-screen subtitles or watermarks.

### 4B. Chinese Mandarin Spoken Dialogue & Anti-Looping Pattern
- Convert years/numbers to spoken Chinese (`2027年` → `二零二七年`).
- Disambiguate polyphones via colloquial homophones/pinyin (`凑活 còu huo`, `薄纸 báo zhǐ`).
- Enforce single-pass delivery + silent reaction hold:
```text
He speaks calmly and steadily ONCE in a grounded mature male Mandarin voice: "二零二七年的东西，可不能凑活。" with natural lip-sync and subtle head movement, then pauses and holds a quiet observant gaze without repeating the line.
```
