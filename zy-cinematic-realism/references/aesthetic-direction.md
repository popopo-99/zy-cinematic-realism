<!--
Copyright (c) 2026 ZY / popopo-99
SPDX-License-Identifier: CC-BY-NC-4.0
-->

# Aesthetic direction

## Decide what must read

Read the brief, approved examples, Primary Medium, display size and locked facts. Finish the sentence “At this moment the viewer should notice ___ before ___ because ___.” A withheld reveal, discomfort or ambiguity can be intentional. For a poster test the intended phone crop. For a sequence identify the intended change across beats. Avoid universal beauty scores.

- **Create** — choose one relevant device below and express it in visible terms. Preserve the user's style even when another medium would be technically easier. Route blocking through [Film language](film-language.md).
- **Review** — distinguish observed evidence, interpretation and proposed trial. Inspect the full image, a small view and the relevant detail. Compare adjacent frames before judging movement. If only the brief is present, label any predicted failure as a hypothesis.
- **Compare** — lock the purpose, crop, size and time range across candidates. Check constraints first, then the intended reading, then finish. State a specific advantage and cost for the preferred option. If neither passes, identify the common blocker. If both pass and the difference is taste, say so.
- **Repair** — preserve what works. Make the smallest authorized change with one visible pass condition. When the relevant variable is locked, choose another or report the conflict. Never claim a trial improved the result until new evidence arrives.

## Six lenses

| Discipline | Question and evidence | One possible trial | When to leave it alone |
|---|---|---|---|
| Photography | Does a highlight wrap around stone, skin and polished metal identically? Inspect adjacent surfaces facing the same source. | Break the broad specular reflection only on the rough stone, keeping the shared source. | A wet surface or graphic illustration may deliberately unify reflections. |
| Art direction | Do props carry a story or compete with the lead? Locate the highest contrast edge outside the action. | Reduce contrast on that prop, keeping its shape and position. | The prop may be the planted clue. |
| Character acting | Does the gaze land on the object that motivates the gesture? Compare eye line, shoulder and hand. | Hold the hovering hand short of contact while the eyes settle on the object. | A posed portrait or deliberate dissociation can require an averted gaze. |
| Animation | Is a still awkward because it is an in-between? Compare anticipation, contact and recovery silhouettes. | Restore one planted contact before moving the torso forward. | Preserve intentional smear frames, held drawings and stylized anatomy. |
| Design history | Which visible construction rule from an approved reference carries the period? Check geometry, lettering, production marks or repeated proportions. | For a stepped façade echoed in a title, repeat its interval in the letter spacing instead of adding ornaments. | Treat period labels as leads. Do not claim provenance from appearance. Check a primary collection or catalog before historical attribution. |
| Visual perception and editing | After a transition, does the eye have time to acquire the new subject? Compare the departing bright area to the incoming silhouette. | Keep a single shared point of attention across the transition or borrow a short hold from setup. | A deliberate disorienting cut may be the emotional point. Respect continuous takes and total timing. |

## Distinguish medium from defect

- Cel animation: preserve designed blacks, flat color, line economy and exposure cadence. Check pose, overlap and silhouette before adding texture. A disappearing contour can still read from adjacent negative space.
- Painting and print: inspect changes in edge softness, stroke scale, ink coverage and paper. Preserve deliberate broken edges and registration shifts. Avoid a blanket “sharpen” instruction.
- Photography and CG: compare occlusion, contact, perspective, light direction and material response locally. A shallow focus plane can justify lost detail. Check whether compression introduced the artifact.
- Brand layouts: check approved copy and logo shape at target size before ornament. Preserve clear space and alignment. Separate a text fidelity issue from a style preference.

## Optional visual proof

In a source checkout with Python and Pillow 9.1+, run `python scripts/aesthetic_proof.py frame1.jpg frame2.jpg -o proof.png`. Use 1–12 ordered stills and a fresh output name. The installed Skill can use the same checks by inspection without the script.

Read each row left to right: thumbnail for hierarchy, grayscale for tonal separation, blurred grayscale for broad masses. Transparent inputs are shown on gray. The preview is not color-managed. Color alone may distinguish a subject. Never reject work solely because grayscale or blur hides detail. For video these views cannot establish motion, audio or frame-accurate timing.

## Delivery

Answer in the user's language. Lead with the decision and a location or timestamp. Explain one consequence, give one copyable replacement clause if warranted and state how to compare it. For prompt-only, silently apply the decision and return only the requested prompt. Avoid generic additions like “more cinematic”, film grain or more detail without a visible purpose.
