---
name: product-locked-video
description: End-to-end 4-stage commercial workflow (v2.1) for turning raw product or human photos, benchmark videos, colloquial briefs, or ready scripts into high-fidelity, zero-tamper vertical (9:16) videos and digital-human assets. Covers Stage 0 (3-entry-path planning: benchmark breakdown, colloquial brief, or ready script), Stage 1 (product white/transparent studio sheets + single-source character normalization with exact height/weight, 6-panel turnaround, native transparent PNG cutouts & talking-head scene stills), Stage 2 (2K locked keyframes, one-take fixed-tripod start/end pairs, gravity-friendly choreography & platform compliance QA), and Stage 3 (verified direct video generation via Gemini API or lossless sandbox rendering). Supports Commercial SaaS Mode and Owner Mode.
---
# Product-Locked Video (v2.1 Commercial 4-Stage Pipeline)

Turn raw product photos, real-person video clips, benchmark videos, colloquial scene ideas, or finished scripts into high-fidelity, zero-tamper vertical (`9:16`) promotional videos and reusable digital-human base assets. This skill eliminates AI hallucination on calligraphy, printed text, deliberate masking stickers, embossed reliefs, currency/religious compliance, and human facial/body identity by separating **Stage 0 (3-Entry Planning)**, **Stage 1 (Asset Normalization)**, **Stage 2 (Locked Keyframes & One-Take Continuity)**, and **Stage 3 (Verified Direct Video Execution)**.

## Deployment Mode Switch (CRITICAL)

- **Commercial SaaS Mode (DEFAULT for external platforms, paid apps, and third-party Agents)**:
  - **Direct Video Execution**: After the user confirms Stage 2 keyframe(s) and Stage 3 motion/dialogue choreography, **directly execute video generation** via Gemini Video API (`scripts/gemini_api_pipeline.py` or native video tool) or sandbox renderer. **STRICTLY PROHIBITED**: Do **NOT** output copy-paste prompts formatted for external third-party video platforms (Muse, Seedance, Kling, Flow).
  - **Script & Visual Outline Deliverables**: Output **platform-agnostic** dramatic scripts + universal visual prompt outlines (shot size, psychological & emotional cues, observable micro-expressions, action, lighting, product lock points, camera movement). Keep psychological cues and subtext in scripts to help non-professional actors and leave audience imagination; translate them into observable micro-expressions and pauses in the visual outline.
- **Owner / Internal Dev Mode (ONLY when explicitly requested by the skill owner)**:
  - May output ready-to-paste external platform prompts alongside locked keyframes when native video quota pauses or cross-platform testing is requested.

---

## Stage 0: Three-Entry-Path Production Planning

Always accept **any of three flexible entry paths** without forcing the user into a single workflow:
1. **Path A — Benchmark Video Breakdown**: User uploads a reference/competitor video → extract key cut frames & spoken transcript → map out a shot-by-shot replacement plan using the user's locked product/character assets.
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
   - Explicitly lock exact **numerical age, height, weight, and build** (e.g., `178 cm, 71 kg — tall, lean, well-proportioned upright physique`) inside `character_card.json` alongside speaking micro-expressions and signature hand gestures.
2. **Master Character Deliverables**:
   - **2K 9:16 Vertical Hero Portrait** + **2K 3:2 6-Panel Turnaround Sheet** (top row: front/side/back full-body on one ground line; bottom row: front/3-quarter/side head-and-shoulders; flat light-grey backdrop, identical unified wardrobe, zero text/labels).
   - Run `scripts/crop_character_sheet.py` to auto-crop 6 clean individual tiles (`crops/`) for downstream Stage 2 calls.
   - **Digital-Human Ready Stills (On Request)**:
     - **2K Native Transparent PNG Half-Body Cutout** (pure alpha channel, razor-clean hair/shoulders, zero checkerboard) for instant compositing in Jianying / Jianmeng / PS.
     - **2K Waist-Up Talking-Head Scene Stills** (even front-side face lighting, natural desk posture, clear lip-sync framing) for driving long-form voice-cloned digital humans.
3. **Sheet-to-Scene Safety Guard**: Never pass the raw 6-panel grid as a video first frame. Always use cropped tiles with: `"Use references for identity only. Do not copy sheet layout, labels or grey backdrop. No grid, no picture-in-picture."`

---

## Stage 2: 2K Locked Keyframes, One-Take Continuity & Compliance QA

### Resolution, One-Take Tripod & Physics Rules
- **2K Minimum Floor**: Always generate at `2K` (`image_size="2K"`) whenever product calligraphy, reliefs, packaging, or human faces appear.
- **One-Take Locked-Tripod Continuity**: For multi-clip seamless sequences (`Shot 1 → Shot 2 → Shot 3`), derive EVERY sequential keyframe directly from the previous keyframe on the **exact same locked-off tripod angle, table/background, lighting, and prop set** — never switch camera angle, table, or coin/prop type mid-sequence unless an intentional cut is scripted.
- **Clean Start-Frame Rule (Multi-Beat Motion)**: For multi-beat dynamic animations (e.g., drop → glow → leap → talk), keep the Start Frame completely calm and static — NEVER pre-place floating/mid-air objects in the Start Frame, or the video model will misread motion direction and scramble the beat sequence.
- **Gravity-Friendly Choreography**: When an object teeters on a sharp drop-off edge, fighting gravity backward often fails in diffusion video models. Prefer **gravity-aligned staging** (let it drop naturally onto a surface first, then trigger a clear visual cue like a warm golden glow from the hero product to pull all items cleanly upward into the product).

### Short-Video Platform Compliance Red Lines
- **Currency & Legal Tender**: Softly blur/remove official central bank text (e.g., `"中国人民银行"`, `"元"`, year stamps) on coins/banknotes, keeping only a generic subtle embossed numeral (e.g., `"1"`) and metallic rim so it reads unmistakably as a coin without triggering currency-audit flags.
- **Secular Traditional Architecture & Background Figures**: Keep traditional/ancient courtyard settings strictly secular — ZERO religious emblems (no Taiji/Bagua), ZERO plaques/signboards, ZERO statues/incense altars, ZERO readable text. Distant atmospheric background figures in traditional robes must be shown strictly from behind (back views only, zero visible faces).
- **Digital-Human Publishing Hygiene**: Break spoken scripts into short lines (~10–15 Chinese characters per line) to prevent AI lip-sync stiffness, and apply platform-required AI-generated content disclosures on publication.

### Mandatory Visual QA Gate
Inspect every generated keyframe before Stage 3: verify verbatim product reliefs/text, deliberate stickers, likeness/build accuracy, tripod alignment across adjacent shots, and compliance red lines. Fix defects with single-variable image edits before spending video quota.

---

## Stage 3: Verified Direct Video Generation

1. **Pre-Generation Confirmation**: Confirm exact beat-by-beat choreography, camera lock, speaking subject (including any anthropomorphic talking-mouth VFX), verbatim dialogue, and SFX before invoking video generation.
2. **Route Selection**:
   - **Route A — Direct Gemini Video API (Live Motion, People, VFX, Audio, Start→End Interpolation)**: Call `scripts/gemini_api_pipeline.py generate-video` or native video tool (`--aspect-ratio 9:16`, `--first-frame`, optional `--last-frame`, `--ref-images`, native audio with spoken lines in double quotes). Note: `veo-3.1-*-preview` shut down Oct 22, 2026; target `gemini-omni-1.2-flash` or GA Veo on Enterprise Agent Platform. Download immediately (2-day retention).
   - **Route B — Sandbox Lossless Camera Move**: Use `scripts/render_push_in.py` for static 2–5s product/calligraphy push-in or pull-out transitions with zero video quota and zero text softening.
   - **Route C — Sandbox Same-Angle VFX Glow Transform**: Use `scripts/render_vfx_transform.py` strictly for static architectural/doorframe glow transformations with zero live human motion.
3. **Final Video QA & Single-Variable Iteration**: Extract start/middle/end frames via `scripts/qa_extract_frames.py` to check text/relief lock, physics trajectories, and face consistency; iterate one variable at a time.

---

## Gotchas

- **Never mix disparate human reference photos**: Single-source video frames + exact height/weight prevent face drift and body-build errors.
- **Never fight strong gravity priors unnecessarily**: Design choreography that works with natural physics first, then triggers magical/hero product payoff.
- **Never put mid-air objects in a multi-beat Start Frame**: Keep Start Frames clean and static so Start→End interpolation follows exact beat order.
- **Never re-describe product calligraphy in detail during video generation**: Let the locked 2K keyframe hold the pixels; describe only motion, lighting, and audio.
- **Never leak external-platform prompts in Commercial SaaS Mode**.
