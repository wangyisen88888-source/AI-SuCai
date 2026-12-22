---
name: product-locked-video
description: 'End-to-end 4-stage commercial workflow (v2.2) for turning raw product or human photos, benchmark videos, colloquial briefs, or ready scripts into high-fidelity, zero-tamper vertical (9:16) videos and digital-human assets. Covers Stage 0 (3-entry-path planning: benchmark breakdown, colloquial brief, or ready script), Stage 1 (product white/transparent studio sheets + single-source character normalization with exact height/weight, anti-big-head PIL downward outpainting, 6-panel turnaround, native transparent PNG cutouts & talking-head scene stills), Stage 2 (2K locked keyframes, one-take fixed-tripod & 360° stationary orbital continuity, batch video character-swap pivot, gravity-friendly choreography & 2026 Douyin visual compliance QA), and Stage 3 (verified direct video generation via Gemini API with Chinese Mandarin TTS normalization & anti-looping pacing, or lossless sandbox rendering). Supports Commercial SaaS Mode and Owner Mode.'
---
# Product-Locked Video (v2.2 Commercial 4-Stage Pipeline)

Turn raw product photos, real-person video clips, benchmark videos, colloquial scene ideas, or finished scripts into high-fidelity, zero-tamper vertical (`9:16`) promotional videos and reusable digital-human base assets. This skill eliminates AI hallucination on calligraphy, printed text, deliberate masking stickers, embossed reliefs, currency/religious/platform compliance, and human facial/body identity by separating **Stage 0 (3-Entry Planning)**, **Stage 1 (Asset Normalization)**, **Stage 2 (Locked Keyframes & Continuity)**, and **Stage 3 (Verified Direct Video Execution)**.

## Deployment Mode Switch (CRITICAL)

- **Commercial SaaS Mode (DEFAULT for external platforms, paid apps, and third-party Agents)**:
  - **Direct Video Execution**: After the user confirms Stage 2 keyframe(s) and Stage 3 motion/dialogue choreography, **directly execute video generation** via Gemini Video API (`scripts/gemini_api_pipeline.py` or native video tool) or sandbox renderer. **STRICTLY PROHIBITED**: Do **NOT** output copy-paste prompts formatted for external third-party video platforms (Muse, Seedance, Kling, Flow).
  - **Script & Visual Outline Deliverables**: Output **platform-agnostic** dramatic scripts + universal visual prompt outlines (shot size, psychological & emotional cues, observable micro-expressions, action, lighting, product lock points, camera movement). Keep psychological cues and subtext in scripts to help non-professional actors and leave audience imagination; translate them into observable micro-expressions and pauses in the visual outline.
- **Owner / Internal Dev Mode (ONLY when explicitly requested by the skill owner)**:
  - May output ready-to-paste external platform prompts alongside locked keyframes when native video quota pauses or cross-platform testing is requested.

---

## Stage 0: Three-Entry-Path Production Planning

Always accept **any of three flexible entry paths** without forcing the user into a single workflow:
1. **Path A — Benchmark Video Breakdown**: User uploads a reference/competitor video (or batch of clips) → audit with `ffprobe`/`ffmpeg`, skip clips without target subjects, extract key cut frames & spoken transcript → map out a shot-by-shot replacement plan using the user's locked product/character assets.
2. **Path B — Colloquial Brief**: User describes a scene or idea conversationally → convert into director-grade shot beats, camera framing, and required stills.
3. **Path C — Ready Script Direct Input**: User supplies a finished script → lock directly to normalized product/character references and split into a shootable shot list.

**Unified Output Gate**: Before generating stills or spending video quota, present a concise **Production Plan Table** (Shot #, time range, visual action, generation mode: Single-Still I2V vs. Start→End Interpolation, required stills count, voiceover/SFX) and wait for user approval.

---

## Stage 1: Asset Normalization (Products, Characters & Digital-Human Stills)

Never feed messy real-life product photos or mixed casual selfies directly into a video model. Normalize assets into reusable 2K reference masters first.

### 1A. Product Studio Normalization & Asset Lock Ledger
1. Inspect uploaded product photos and record the **Product Lock Ledger**:
   - Exact component count, spatial arrangement, and proportions.
   - Verbatim text/calligraphy (Traditional vs. Simplified) and multi-side reliefs (e.g., front vs. side medallions).
   - Material, embossing, and **deliberate special marks** (e.g., yellow masking stickers covering specific areas) that models must preserve.
2. Normalize cluttered photos into clean 2K studio masters (pure white background, 3-view turnaround sheet, or native transparent PNG). Never invent or alter product reliefs.

### 1B. Character Identity & Digital-Human Normalization
1. **Single-Source Identity Anchoring (Anti-"Chimera" Rule)**:
   - NEVER mix disparate photo types (e.g., studio blue-background ID photos with headwear + casual multi-hairstyle videos) into the same generation call — averaging disparate references widens the face, shifts apparent age, and breaks likeness.
   - Anchor strictly to **1–2 crisp frames extracted from the user's single primary reference video** (if a video exceeds VM sync limits, ask for a trimmed 4–5s clip or 1–2 direct screenshots).
   - Explicitly lock exact **numerical age, height, weight, and build** (e.g., `178 cm, 70 kg — tall, lean, well-proportioned upright physique`) inside `character_card.json` alongside speaking micro-expressions and signature hand gestures.
2. **Portrait Outpainting Anti-Big-Head Rule (`单图扩图防头大`)**:
   - When expanding a close-up frontal face into a 3:4 half/full-body master portrait, **NEVER** rely on raw text zoom-out (causes oversized head-to-shoulder drift).
   - Composite the exact approved face/shoulders onto a Python PIL 3:4 neutral light-grey (`#E5E4E0`) canvas at exact head-to-body scale (e.g., `1752×2336`, face+shoulders `target_w ≈ 62%` of canvas width → head ~19.5% of total height for a tall 8-head build), then outpaint **strictly downward** while keeping the original face pixels untouched.
3. **Master Character Deliverables**:
   - **2K 3:4 / 9:16 Vertical Hero Portrait** + **2K 3:2 6-Panel Turnaround Sheet** (top row: front/side/back full-body on one ground line; bottom row: front/3-quarter/side head-and-shoulders; flat light-grey backdrop, identical unified wardrobe, zero text/labels).
   - Run `scripts/crop_character_sheet.py` to auto-crop 6 clean individual tiles (`crops/`) for downstream Stage 2 calls.
   - **Digital-Human Ready Stills (On Request)**:
     - **2K Native Transparent PNG Cutout** (pure alpha channel, razor-clean hair/shoulders, zero checkerboard) for instant compositing in Jianying / Jianmeng / PS.
     - **2K Waist-Up Talking-Head Scene Stills** (even front-side face lighting, natural desk posture, clear lip-sync framing) for driving long-form voice-cloned digital humans.
4. **Sheet-to-Scene Safety Guard**: Never pass the raw 6-panel grid as a video first frame. Always use cropped tiles with: `"Use references for identity only. Do not copy sheet layout, labels or grey backdrop. No grid, no picture-in-picture."`

---

## Stage 2: 2K Locked Keyframes, Continuity & Compliance QA

### Resolution, One-Take Tripod, 360° Orbit & Physics Rules
- **2K Minimum Floor**: Always generate at `2K` (`image_size="2K"`) whenever product calligraphy, reliefs, packaging, or human faces appear.
- **One-Take Locked-Tripod Continuity**: For multi-clip seamless sequences (`Shot 1 → Shot 2 → Shot 3`), derive EVERY sequential keyframe directly from the previous keyframe on the **exact same locked-off tripod angle, table/background, lighting, and prop set** — never switch camera angle, table, or coin/prop type mid-sequence unless an intentional cut is scripted.
- **360° Stationary Orbital Continuity (`原地 360° 环绕一镜到底`)**:
  - Intermediate rear-view keyframe (Frame 2) MUST lock the **exact same camera distance, focal length, and chest-up head-to-shoulder scale** as Frame 1 & Frame 3, with protagonist feet planted stationary (no walking forward).
  - When splitting 360° into two 180° clips, **Part 2 MUST start from Part 1's exact ending posture** (e.g., lowered-head rear view → continue same counter-clockwise orbit → clean brake on frontal reveal → slow deliberate head/chin lift). In post (Jianying), apply a **curve-speed ramp (`曲线变速`)** compressing total runtime to ~4s so the heavy bass drop hits right on the slow head-lift frame.
- **Clean Start-Frame Rule (Multi-Beat Motion)**: For multi-beat dynamic animations (e.g., drop → glow → leap → talk), keep the Start Frame completely calm and static — NEVER pre-place floating/mid-air objects in the Start Frame, or the video model will misread motion direction and scramble the beat sequence.
- **Gravity-Friendly Choreography**: When an object teeters on a sharp drop-off edge, fighting gravity backward often fails in diffusion video models. Prefer **gravity-aligned staging** (let it drop naturally onto a surface first, then trigger a clear visual cue like a warm golden glow from the hero product to pull all items cleanly upward into the product).

### Batch Video Character-Swap Pivot (`视频批量换人无损替代法`)
When direct video-to-video character replacement fails or is unsupported on speech-containing clips:
1. **Batch Audit First**: Inspect all uploaded clips with `ffprobe`/`ffmpeg`, skip clips where the target person never appears, and classify every needed shot (frontal speaking, multi-person co-frame, over-the-shoulder back/profile, blurred background).
2. **Workspace-Root Frame Extraction**: Extract crisp reference frames directly into the sandbox workspace root (avoid `artifacts/` subpaths if rejected by image-reference URI rules).
3. **Lock All Keyframes Before Spending Video Quota**: Generate 1:1 character-swapped keyframes for every required shot first, strictly preserving co-stars, props, lighting, and backgrounds while replacing character-specific gestures (e.g., beard-stroking → relaxed hand-clasping or resting at waist) to prevent anachronistic artifacts.
4. **Sequential I2V + Timeline Mute-Overlay**: Regenerate each locked shot via fresh I2V (`image_references` only, no `video_references`), then mute and overlay onto the original timeline in Jianying so original voiceover and cut rhythm stay 100% intact.

### Short-Video Platform Compliance Red Lines (2026 Battle-Tested)
- **Matrix / Phone-Wall Moderation (`矩阵打粉`过审)**: NEVER depict razor-sharp physical smartphone racks with tangled charging cables and bottom power strips (triggers grey-market phone-farm / `灰产群控` rejections). Preserve business identity by using either a **heavily f/1.4 shallow-DOF blurred real smartphone wall with zero bottom power-strip clutter** OR a stylized digital/floating matrix wall.
- **Crowd Emotion Moderation (`人群防恐怖/暴力拒审`)**: NEVER depict aggressive pointing fingers, clenched fists, or snarling horror-lit faces (triggers violence/horror rejections). Replace with ordinary everyday bystanders holding their bellies laughing, covering mouths snickering, or whispering mockingly.
- **Spoken Compliance vs. Visual Efficacy Iron Rule (`嘴上合规留白，画面演透功效寓意`)**: Keep spoken dialogue free of feudal superstition or absolute efficacy promises (frame around craftsmanship and tradition), **while NEVER neutering visual storytelling** — convey the product's core desire/payoff clearly through observable visual events and social proof.
- **Currency & Legal Tender**: Softly blur/remove official central bank text (e.g., `"中国人民银行"`, `"元"`, year stamps) on coins/banknotes, keeping only a generic subtle embossed numeral (e.g., `"1"`) and metallic rim.
- **Secular Traditional Architecture & Background Figures**: Keep traditional/ancient courtyard settings strictly secular — ZERO religious emblems (no Taiji/Bagua), ZERO plaques/signboards, ZERO statues/incense altars, ZERO readable text. Distant atmospheric background figures in traditional robes must be shown strictly from behind.
- **AI Content Labeling & Digital-Human Hygiene**: Break spoken scripts into short lines (~10–15 Chinese characters per line) for natural lip-sync, and apply platform-required AI-generated content disclosures on publication.

### Mandatory Visual QA Gate
Inspect every generated keyframe before Stage 3: verify verbatim product reliefs/text, deliberate stickers, likeness/build accuracy, tripod/orbit alignment across adjacent shots, and compliance red lines. Fix defects with single-variable image edits before spending video quota.

---

## Stage 3: Verified Direct Video Generation

1. **Pre-Generation Confirmation**: Confirm exact beat-by-beat choreography, camera lock, speaking subject (including any anthropomorphic talking-mouth VFX), verbatim dialogue, and SFX before invoking video generation.
2. **Chinese Mandarin Dialogue & Anti-Looping Normalization** (PaddleSpeech & multilingual dubbing best practices):
   - **Text Normalization**: Expand numerals and years into spoken Chinese words (`2027年` → `二零二七年`), and substitute colloquial homophones or annotate polyphones (`凑活 còu huo`, `薄纸 báo zhǐ`) to prevent mispronunciation.
   - **Single-Pass Anti-Looping Pacing**: Keep video prompts concise (`<160 words`), enclose the exact spoken line in double quotes (`"..."`), and explicitly instruct **single-pass delivery followed by a quiet silent reaction/gaze hold** so the model never loops or repeats dialogue.
3. **Route Selection**:
   - **Route A — Direct Gemini Video API (Live Motion, People, VFX, Audio, Start→End Interpolation)**: Call `scripts/gemini_api_pipeline.py generate-video` or native video tool (`--aspect-ratio 9:16`, `--first-frame`, optional `--last-frame`, `--ref-images`, native audio with spoken lines in double quotes). Note: `veo-3.1-*-preview` shut down Oct 22, 2026; target `gemini-omni-1.2-flash` or GA Veo on Enterprise Agent Platform. Download immediately (2-day retention).
   - **Route B — Sandbox Lossless Camera Move**: Use `scripts/render_push_in.py` for static 2–5s product/calligraphy push-in or pull-out transitions with zero video quota and zero text softening.
   - **Route C — Sandbox Same-Angle VFX Glow Transform**: Use `scripts/render_vfx_transform.py` strictly for static architectural/doorframe glow transformations with zero live human motion.
4. **Final Video QA & Single-Variable Iteration**: Extract start/middle/end frames via `scripts/qa_extract_frames.py` to check text/relief lock, physics trajectories, and face consistency; iterate one variable at a time.

---

## Gotchas

- **Never mix disparate human reference photos**: Single-source video frames + exact height/weight prevent face drift and body-build errors.
- **Never text-zoom-out a close-up face**: Use a PIL 3:4 neutral canvas to lock exact head-to-body ratio and outpaint downward only.
- **Never keep fighting unsupported V2V speech edits**: Pivot immediately to frame extraction → 1:1 swapped keyframes → fresh I2V → mute-overlay on original audio timeline.
- **Never leave raw numerals or open-ended pauses in Chinese dialogue prompts**: Normalize years/numbers into spoken characters and require single-pass delivery + silent gaze hold.
- **Never fight strong gravity priors unnecessarily**: Design choreography that works with natural physics first, then triggers magical/hero product payoff.
- **Never put mid-air objects in a multi-beat Start Frame**: Keep Start Frames clean and static so Start→End interpolation follows exact beat order.
- **Never re-describe product calligraphy in detail during video generation**: Let the locked 2K keyframe hold the pixels; describe only motion, lighting, and audio.
- **Never leak external-platform prompts in Commercial SaaS Mode**.
