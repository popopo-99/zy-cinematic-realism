<!--
Copyright (c) 2026 ZY / popopo-99
SPDX-License-Identifier: CC-BY-NC-4.0
-->

# Midjourney V9

Checked 2026-12-16 against [Version](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version). Refresh if the default or controls change.

1. Ordinary MJ generation uses V9. Preserve a supplied version lock. Existing-image repair, local replacement and recombination go to the [V8.2 Edit Model](midjourney.md) even for V9 sources. Specify change, protected regions and reference roles. Never pass generation flags to an edit instruction.
2. Start from one visible instant. Specify subject, action, foreground occlusion, depth order, viewpoint, light direction, medium and only active Decode rules. Use extra space for spatial relations, exact lettering and material differences. Preserve literal copy in quotes and inspect it after generation.
3. Image Prompt guides content and composition. Style Reference guides appearance. Use only supplied references. For identity-critical reuse prefer editing. Exclude Omni/Character Reference flags and :: multi-prompts.
4. Append supported controls only. Keep aspect ratio. Use --v 9 for a version lock. Offer --thinking as an optional second trial for complex spatial relationships, or include when requested. Place it last. Never silently activate it, Raw or personalization. The 4K upscaler is a post-selection action.
5. For a motion handoff, leave room along the action vector. Export first-frame facts and invariants separately from parameters. Compare both trials on blocking, identity and negative space before upscaling.

Example, locked V9 with Thinking requested:

Two runners above a rain-dark city, the black-clad runner high at frame left reaching diagonally toward a white coat low at right, a clear gap between their hands, amber windows receding straight down beneath them, hand-painted cel animation, hard violet shadows --ar 16:9 --v 9 --thinking
