---
name: ecommerce-ad-director
description: Commercial e-commerce and paid-ad (Qianchuan/Douyin/short-video) script director and universal storyboard engine. Use when the user uploads a product image, describes a product, shares a competitor ad video, or asks to write, adapt, or batch-generate dramatic, high-retention, educational, or contrast-driven e-commerce scripts, modular hook variants, and platform-agnostic visual prompt outlines for downstream video tools or SaaS platforms.
---
# ecommerce-ad-director

Turn any product photo, colloquial brief, competitor ad video, or draft script into a ready-to-shoot, high-retention e-commerce ad directing package: a modular script (multiple non-derivative dramatic hooks + one reusable evergreen sales body), a platform-agnostic visual prompt outline, and a compliance audit.

## When to Use

- The user uploads a product image and briefly states the product name, features, or selling points, asking for paid-ad or short-video scripts.
- The user wants dramatic, humorous, educational, high-contrast, or storytelling openings that hook viewers within 3 seconds without feeling like a hard ad.
- The user provides a competitor video and wants to extract its winning structure and generate fresh, original variants.
- The user needs a platform-agnostic script and visual prompt outline to review creative quality first, before sending approved scripts to downstream video generation software or shooting teams.

## Core Operating Principles

1. **Platform-Agnostic Commercial Delivery**: Never bind output to any single video generation tool (such as Muse, Seedance, Kling, Runway, or Veo) or emit proprietary tool syntax unless the user explicitly asks for a specific platform in an internal session. Output universal cinematic direction so any downstream tool or human crew can execute it.
2. **Modular Hook-Swapping Architecture**: Separate high-variance hooks (first 12-20 seconds) from the high-trust conversion core (45-80 seconds). Lock one proven evergreen sales body and pair it with 3 distinct, non-overlapping opening hooks for A/B ad testing.
3. **Anti-Template Originality**: Never lazily swap nouns on a single reference video. Draw from distinct creative archetypes in `references/style-matrix.md` so every hook tests a genuinely different audience angle and emotional trigger.
4. **Psychological Depth and Imaginative Space**: Explicitly include character psychological states, subtext, and parenthetical emotional cues in the script. Non-professional actors rely on emotional intent to perform naturally, and viewers need subtext to feel resonance. When writing the visual prompt outline, translate those psychological states into observable micro-expressions, eye movement, posture, and pacing.
5. **Verbal Compliance, Visual Efficacy (`嘴上合规留白，画面演透功效寓意`)**: Never let compliance scrubbing flatten a script into a bland craftsmanship lecture that loses commercial desire or emotional contrast. Keep spoken dialogue free of restricted efficacy or superstition claims, while dramatizing the product's core desire payoff (prosperity, busy shop, admirers/social magnetism, gifting, household harmony) unmistakably through high-frequency visual events and observable reactions.
6. **Spoken Authenticity Over AI Prose**: Write how real people speak. Keep spoken clauses short (target under 15 Chinese characters per breath), concrete, and sensory. Eliminate corporate buzzwords, lecturing tone, and stiff AI transition phrases.
7. **Clean Script Output**: Do not insert platform self-labeling prompts (such as "剧情演绎" reminders) into scripts or visual outlines; operators handle platform declarations during upload.

## Workflow

### Step 1: Identify Intake Mode and Extract Product Visual DNA

Determine which entry path the user provides:

- **Mode A (Product Photo + Brief)**: Inspect the product image directly. Extract a concrete **Product Visual Lock DNA** (shape, proportions, material texture, finish, exact colors, relief/text details, base or accessories, and key anti-distortion anchors). Ask at most 1 brief clarifying question only if core selling points are completely missing; otherwise proceed directly with sensible commercial assumptions.
- **Mode B (Competitor Video Breakdown)**: Analyze the reference video's 0-3s visual hook, copy hook, pacing cuts, emotional turns, and conversion body. Identify what is structurally reusable versus what must be reinvented so outputs are original rather than clones.
- **Mode C (Existing Script Upgrade / Hook Expansion)**: Keep the validated conversion logic, diagnose flat pacing or compliance risks, and generate 3-5 fresh opening hooks plus a universal visual prompt outline.

### Step 2: Select 3 Non-Overlapping Creative Archetypes

Consult `references/style-matrix.md` and pick **3 completely different style archetypes** matched to the product's buyer segments (for example: one broad-reach curiosity/comedy hook, one high-intent social/lifestyle subtext hook, and one sensory/contrarian hook).

Verify that each opening follows an **Emotional Rollercoaster** arc:

- **0-3s Pattern Interrupt**: Immediate visual contrast, sound break, micro-spectacle, or sharp interpersonal conflict.
- **3-12s Dramatic Escalation and Reversal**: Plant the core product concept naturally through conflict, curiosity, or payoff rather than lecturing.
- **2s Bridge Cut**: A sharp visual or emotional pivot that snaps the viewer into the evergreen sales body seamlessly.

### Step 3: Draft Layer 1 - Complete Directing Script

Follow `references/script-and-visual-templates.md` to write:

1. **Product Visual Lock DNA** (3-4 crisp bullets anchoring the product's exact look across all shots).
2. **3 Modular Opening Hooks (A / B / C)**, each with timecodes, shot sizes, psychological states and parenthetical emotional cues, spoken dialogue, key sound effects, and the 2-second bridge into the sales body.
3. **1 Reusable Evergreen Sales Body (45-60s)** covering empathy/cultural context, tactile craft/detail demonstration, multi-scenario usage to remove buyer hesitation, and a soft, natural conversion close.

### Step 4: Draft Layer 2 - Platform-Agnostic Visual Prompt Outline

Follow the table format in `references/script-and-visual-templates.md`. For every key shot, specify:

- Shot ID and script segment
- Shot size and camera movement
- Subject, observable micro-expressions, and physical actions (translating Layer 1 psychology into camera-readable cues)
- Environment, lighting, and exact product visual lock anchors
- Audio design, caption emphasis, and cut rhythm (1.5-3s cadence for high-energy openings)

### Step 5: Run Compliance Firewall and Quality Audit

Check every line and visual beat against `references/compliance-firewall.md` before finalizing:

- Replace all absolute superlatives, time-bound efficacy promises, medical/cosmetic restricted claims, superstition/metaphysics red-line phrases, and fake official endorsements with safe, sensory, or cultural equivalents—while ensuring visual beats still deliver full emotional payoff.
- Flag and replace high-risk visual moderation triggers (sharp phone-farm racks with power strips, aggressive pointing/snarling horror crowds).
- Include a compact **Compliance Rewrite Table** showing high-risk raw selling points alongside their compliant script translations.
- Read dialogue aloud mentally to strip any stiff AI phrasing ("不仅...而且...", "综上所述", "值得注意的是").

## Continuous Iteration Protocol

When the user tests a script in live ad campaigns or shares a new high-performing reference format:

- Record the newly validated hook pattern, emotional turn, or niche compliance rule in `references/style-matrix.md` or `references/compliance-firewall.md`.
- Keep new entries concise and structural so the skill evolves across categories without bloating context.

## Gotchas

- **Do not repeat the reference video's costume or plot**: If the user previously showed a folklore-ghost skit or a couple-arguing skit, do not default to those same tropes for the next product. Force fresh archetypes from `references/style-matrix.md`.
- **Do not neuter desire/payoff in the name of compliance**: Keep spoken lines compliant, but let visual storytelling show the full emotional/efficacy reward unmistakably.
- **Do not strip emotional cues**: Never apply rigid cinema-screenplay bans against psychological notes or parenthetical tone cues. Keep them concise and evocative.
- **Do not leak third-party video tool names**: In commercial deliverables, keep visual outlines 100% tool-neutral so the user's downstream platform owns prompt adaptation.
- **Do not overload product claims**: Focus the sales body on 2-3 memorable, visible selling points rather than reciting an entire spec sheet or price/shipping checklist.
