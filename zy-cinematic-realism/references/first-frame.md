<!--
Copyright (c) 2026 ZY / popopo-99
SPDX-License-Identifier: CC-BY-NC-4.0
-->

# First Frame · 选首帧与落点

Use for motion-oriented stills, image-to-video planning or endpoint decisions. Skip for an ordinary poster. Work in the user's language. Keep deliberation and setup out of prompt-only output.

## Storyboard or opening image

Map each source to its actual job before choosing a frame. A style reference informs appearance. A board can describe time or a simultaneous layout. A start image has to work on screen at time zero. Use the user's reported controls, including a required final image if applicable.

- **One space from frame one.** Choose a single panel that fills the delivery crop. Check that a narrow panel still contains the subject, support and travel space after cropping. Prefer the original single frame or a local reframe if the crop breaks it. Translate other panels into action, viewpoint and landing in words. Use a compatible last image only when it is available and useful or required. Never promise timed panel extraction by the generator.
- **Deliberate split screen.** Keep the composite when simultaneous panels or an expanding layout are the intended opening. Describe which boundary moves, which image stays fixed and where the full frame lands. Exact reveal timing can require editing.
- **Incompatible views.** Finish a visible interaction before moving to a viewpoint that hides it. For a gaze following an object, first show the eyes moving with it. Camera tracking alone cannot substitute for gaze. When both cannot fit, name the tradeoff and protect the user's priority. For an unbroken shot, supply a continuous path or flag the conflict. Keep a single generation whenever the supplied controls and brief allow it.

## Pick the moment

1. Read the brief before the image. Record the intended first event, aspect ratio, frame locks and where the shot must end. Honor an explicitly chosen image. If only descriptions are available, label the recommendation provisional. Never claim to have inspected missing pictures.
2. Inspect each candidate in the delivery crop. Imagine roughly three seconds on either side as a hypothesis. Identify a visible cause of the next change: a hand about to open, a loaded foot, a light nearing a face. Quiet shots can use breathing, gaze or reflected light. Preserve finished poses when the brief calls for stillness.
3. Trace the motion path to the edge of frame. Locate space for the first action, a landmark that can survive camera motion, the first obstruction and a recognizable feature at reappearance. In portrait framing test depth before forcing sideways travel. Reject contradictions to identity or locked framing first.
4. When asked for impact, check the thumbnail. Which two shapes tell the viewer what is unusual before motion? For a quiet brief choose the most readable held relation instead. Choose by readability of the next event, feasible arrival, then novelty. Prefer a local fix over redrawing. If no candidate works, name the nearest and one minimal correction. Do not invent numeric precision or demand new art for a repairable crop.
5. For selection, give one winner by supplied label, a visible reason, the first move and one risk. Briefly identify the decisive drawback of each alternative. For a new still, write a single frozen instant with usable room and support. No timecodes or video direction. For a video prompt, start from what is actually visible.

Example: “选 B。右脚离窗框还有一小段，足够看清踩实的瞬间。A 已经踩完，C 裁掉了支撑脚。先跟下坠，踩稳后再转镜头，保住右侧那条亮线。”

## Choose an endpoint

Respect the supplied controls and explicit frame choice first. A model label alone does not establish the user's available inputs.

| Intent | First experiment if available | Failure check |
|---|---|---|
| Explore motion with an open ending | First frame only | Protect the emotional destination while leaving the path open. |
| Enter a specified next pose | Distinct start and end | Compare scale, facing, light, joint reach and distance. Budget a believable approach. |
| Return to the location | First frame with a named landmark | A wider ending can work. Never assert a seamless loop from location alone. |
| Exact visual loop | Same image at both ends if supported | Design the return before the climax. Match direction, motion phase and speed through the join. |
| Paired frames required | A reachable related end pose, or the same image for a loop | If a required input is missing, identify it. Do not pretend it was uploaded. |

When the end state cannot be reached, preserve hard locks. Offer a single change to an open variable such as distance. If only one image is allowed, describe the intended return and mark endpoint fidelity unverified outside a prompt-only response. If no image was provided for text-to-video, design a clear opening in words.

For a controlled endpoint comparison keep the starting image, wording, duration, crop and available controls fixed. Vary only tail input. Review mid-shot invention separately from seam quality via [Motion Review](motion-review.md). A single pair does not establish a general rule.
