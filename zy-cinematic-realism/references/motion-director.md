<!--
Copyright (c) 2026 ZY / popopo-99
SPDX-License-Identifier: CC-BY-NC-4.0
-->

# Motion Director

Use for video prompts, breakdowns and shot timing. Resolve the requested medium before choosing a model. Keep unspecified video targets neutral. A model name on an input image does not select the video model.

For staging choices consult [Film language](film-language.md). For a submitted result start with [Dream Critic](dream-critic.md), then use this workflow only to compile the selected repair. Do not restart diagnosis.

## Project state

Read the most recently confirmed [continuity cards](continuity-cards.md). Track locked identity, wardrobe, medium, palette, screen direction, light and sound, separately from open decisions. Record revisions as old value → new value, affected beats and unchanged locks. Apply local overrides locally. Return a reusable card on request. Do not claim persistence across sessions without saved state.

## Decode moving references

Inspect actual footage when available. Start with a contact sheet and refine around cuts, contact, occlusion and changes in direction. Record observed timestamps, screen positions, motion relative to stable landmarks, transitions and visible changes. Separate subject motion from camera motion. Inspect audio separately or mark it unverified. Distinguish observed facts, interpretations and proposed additions. Never describe a reconstructed prompt as the original. For stills alone, do not infer observed timing. Apply [role routing](reference-role-router.md) and select 3–5 authorized transferable rules.

## Choose motion before writing intervals

For an image-led opening, apply [First Frame](first-frame.md). Treat a submitted start as the actual pose. Retain the first readable gesture and choose the end condition before adding intermediate motion. Keep a requested first act inside its final beat. Never fill leftover time by starting another act.

Use [Film language](film-language.md) to decide what carries attention. Internally trace each beat as entry pose → visible cause → transfer of attention → inherited exit. If adjacent beats can be swapped without changing the result, connect them with a consequence unless the user asked for an associative montage. For a static or meditative brief the change may be a held gaze or a moving reflection.

- For contact, show approach, planted support, weight and release relative to a stable surface. If the moment is muddy, move the biggest camera departure until after the transfer. A foot plants and the knee flexes before the wall rolls into a floor.
- For a motif, let one element change function across the sequence. A paper ribbon attracts the eye, passes near the lens, then outlines a doorway. Transfer the mechanism only within authorized reference roles.
- For a single take trace a physically continuous path through every obstruction. Preserve heading, speed and the tracked object's exit point. For an explicit loop plan the return and match motion phase, light and audio if requested. Share a scene with the ending only when that meets the brief.
- To intensify a selected shot, change one reveal, axis or scale relationship while retaining identity, style and destination. Default to one proposal. Offer distinct alternatives via [Creative Exploration](creative-exploration.md) on request.

## Build the sequence

- Establish the opening and ending states. Allocate contiguous intervals from 0 to the requested duration. Each beat has an intention, one readable action, camera relationship, exit state and audible cue if requested. Respect exact user timings. Check the sum.
- Track positions and momentum across boundaries. Show contact, load, release and recovery when weight matters. For a transformation keep one subject, a visible identity anchor and a continuous trajectory.
- Choose impact to suit the brief. L1 uses an observational hold, L2 motivated reframing, L3 a designed reveal, L4 a readable action reversal, L5 extreme perspective or gravity shifts with a stable landmark. Avoid maximum intensity throughout. Preserve deliberate silence. A single take forbids cuts including hidden edits.
- Distinguish a continuous generation from a continuous shot. Specify transitions only where useful. Keep dialogue verbatim with named speakers, language and room to speak. Do not add dialogue to a silent brief.

## Compile and inspect

Emit a concise global lock paragraph followed by chronological action prose. Keep setup controls and review notes outside the executable prompt. Prompt-only means executable text only. Strip image flags, internal labels and unrelated examples. For a still plus motion request deliver separately labeled outputs unless another format is requested.

Check duration, identity, direction, repeated or missing actors, impossible camera changes and sound sync. If a trial fails, identify the earliest failing beat, change one cause and preserve the preceding exit state. If the shot is overloaded, simplify secondary effects before splitting. Never claim a render was performed without an actual result.
