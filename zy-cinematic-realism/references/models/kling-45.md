<!--
Copyright (c) 2026 ZY / popopo-99
SPDX-License-Identifier: CC-BY-NC-4.0
-->

# Kling 4.5 Preview

Aliases: Kling 4.5, Keling 4.5, 可灵 4.5. Use this Preview profile when established in context. Do not apply it to older versions.

Evidence checked 2026-12-16: [release coverage](https://www.ithome.com/1/041/808.htm) reports a 45 s ceiling and 480p trial / 1080p final options. Recheck the active interface for access, supported durations, inputs and audio. These are upper bounds and options, not guarantees. Do not assume API-only controls exist in the app.

For setup advice, record only the controls actually visible or reported by the user. Keep the evidence date, client or surface, duration choices, frame inputs, audio and preview/final choices separate from the reported ceiling. Leave unknown fields unset. An explicitly supplied interface limit wins when lower.

1. Load [Motion Director](../motion-director.md). Match text-only, first frame or paired frames to supplied assets and available controls. Never invent a required end frame or promise multi-reference support. With one frame start from visible geometry. With two, reserve time to arrive at the final pose.
2. Use the lesser of 45 seconds and the confirmed interface limit. If exceeded, split at a motivated rest or occlusion, restate locks and carry the exit pose into the next clip. Reset local timestamps and retain global ranges in the plan. Example: 60 s at a 45 s cap can use 30 + 30. For a required uninterrupted take beyond the cap disclose the conflict.
3. Use one ordered natural-language prompt per generation. Treat timing as direction, not frame accuracy. For a trial inspect the first contact, midpoint identity and final pose at 480p if offered. Recheck after final generation. Do not guarantee identical rerenders.
4. If audio is available separate ambience, contact sounds and spoken lines. Otherwise keep sound notes for post-production. Never invent a voice reference or fake a generated track.


## Boards and input limits

When the client offers only first and last frames, allocate no intermediate uploads. Use [First Frame](../first-frame.md) to decide whether the uploaded artwork itself belongs on screen. For an intentional triptych, keep the whole layout. For sequential shots, start with a usable single view and describe intervening beats in text. Do not silently assign a style reference as an endpoint. A final image constrains the landing and does not guarantee the path. Supply operating advice separately when requested.

## First test and review

Use [First Frame](../first-frame.md) for endpoint choice. A request for one generation can allow cuts. A request for 一镜到底 rules out visible and hidden cuts. For an uninterrupted take exceeding the confirmed cap, report the conflict before proposing segments. For ordinary split output, assign every segment a reachable exit and restart its local clock at zero.

Use the cheapest suitable preview offered. Compare alternatives by changing one condition at a time. When deciding whether to regenerate, apply [Motion Review](../motion-review.md) inside the critique. Preserve the best preview. A new HD generation can change content. Never assume an account balance, quote a fixed credit price or initiate a paid render from a prompt request.
