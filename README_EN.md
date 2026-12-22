<a id="top"></a>

<picture>
  <source media="(max-width: 768px)" srcset="docs/brand/dream-director-mobile.webp">
  <img width="100%" src="docs/brand/dream-director-desktop.webp" alt="Dream Director v3.0. The DD mark inside a glowing blue and mint cube. Break the Dream · Build it Better">
</picture>

**Dream Director 3.0** is a visual skill for ChatGPT and Codex. Start with a reference, write image prompts, plan shots and review takes.

**[Download v3.0.0](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)**　[Install](docs/getting-started_EN.md)　[Try in chat](docs/chat-starter-en.md)　[Seven films](#motion)　[Tools](#advanced)　[中文](README.md)

<a id="input-card"></a>
<a id="quick-start"></a>
<a id="model-comparison"></a>

### The stance on the left, the surf on the right

<p align="center">
  <a href="docs/images/v2/model-compiler-midjourney.webp"><img width="49%" src="docs/images/v2/model-compiler-midjourney.webp" alt="Image 1, Midjourney. A rider in a silver mask stands beside a black horse."></a>
  <a href="docs/images/v2/model-compiler-nano-banana.webp"><img width="49%" src="docs/images/v2/model-compiler-nano-banana.webp" alt="Image 2, Nano Banana. A wave breaks behind the rider’s shoulder, scattering backlit spray."></a>
</p>

Attach the [left image from Midjourney](docs/images/v2/model-compiler-midjourney.webp) first for the rider and pose, then the [right image from Nano Banana](docs/images/v2/model-compiler-nano-banana.webp) for the spray. Send both originals to Dream Director with this brief.

```text
Use $zy-cinematic-realism.
Keep the rider and pose from image one.
Leave a sliver of sky between the
silver mask and the horse’s head.
Borrow only the surf from image two.
A wave breaks behind her shoulder.
Horse and rider hold their ground
as backlit spray fills the air.
One vertical Midjourney V9 prompt.
```

<sub>This new exercise uses two originals from the [v2.0 four-model comparison](docs/model-comparison.md). The same set includes images from [GPT Image 2](docs/images/v2/model-compiler-gpt-image-2.webp) and [Seedream 5.0 Pro](docs/images/v2/model-compiler-seedream-5-pro.webp).</sub>

<a id="showcase"></a>
<a id="dream-decode"></a>

### Can their eyes meet if neither man turns?

[![Two detectives sit apart on a night bus under cool green lights.](docs/brand/night-bus.webp)](docs/images/hero-night-bus.png)

The interrogation went badly. On the last bus home neither detective speaks. A light passes across the window.

<details>
<summary><strong>Try an eight-second take with this still</strong></summary>

Attach the [night bus](docs/images/hero-night-bus.png) as the only opening frame.

```text
Use $zy-cinematic-realism.
One eight-second take from the back row.
Neither man turns. As the bus passes
a streetlight, two faces appear in
the right window. Their eyes meet
in the glass. Hold for one beat.
The light falls behind the bus.
Only rain streaks remain on the glass.
Keep the deep shadows and cool green
ceiling lights. Kling 4.5 prompt only.
```

Watch once on mute. If you miss the exchange, lengthen just the reflection.

</details>

<details>
<summary>Take the light into a watch repair shop</summary>

```text
Use $zy-cinematic-realism.
Borrow only the color contrast,
shadows and reflections.
Before dawn, a watchmaker closes
a pocket watch at the bench.
Chest-up. Keep a touch of warmth
on the hand and lid. Leave the bus,
detectives and clothes behind.
Give me a Midjourney V9 prompt.
```

[Reference](docs/images/hero-night-bus.webp) · [Five visual rules](docs/dream-decode-example.md) · [Decode Card](zy-cinematic-realism/references/decode-card.md)

</details>

<a id="story-to-frame"></a>

### By the second frame, she leads

[![Three dance concepts. She follows, takes the lead and shares a laugh.](docs/brand/dance.webp)](docs/titanic-story-to-frame.md)

Watch their hands. He leads in the first frame. In the second, she steps ahead and pulls him along. By the time they reach the table, they’re laughing together.

[*Titanic* screenplay exercise and stills](docs/titanic-story-to-frame.md) · [The Last Photograph](docs/last-photo-art-development.md) · [Last Bus Testimony, the reverse shot](docs/last-bus-testimony-asset-pack.md)

<a id="motion"></a>

## Seven films. Which shots survived?

**We dropped this take of *Watching It Go*.** The three-panel storyboard appeared on screen. Even with that first second cut, the far faces woke before the near ones. By the time the nearest eye moved, the train had left the frame.

[Why the shot failed](zy-cinematic-realism/references/motion-cases.md#farewell) · [Who catches the yawn in *Shared Breath*?](zy-cinematic-realism/references/motion-cases.md#breath)

| Film | What to watch |
| --- | --- |
| [White Dove](zy-cinematic-realism/references/motion-cases.md#dove) | Which lock of hair appears as the white wing clears the lens? |
| [Billiards](zy-cinematic-realism/references/motion-cases.md#billiards) | The table returns. Does the cut catch on the third replay? |
| [Nocturne 07](zy-cinematic-realism/references/motion-cases.md#nocturne) | Vera plants her foot on a window frame. The wall rolls into a runway. |
| [No Record Found](zy-cinematic-realism/references/motion-cases.md#missing) | A shadow climbs a trouser leg and casts a shadow of its own. |
| [Where Shooting Stars Come From](zy-cinematic-realism/references/motion-cases.md#meteor) | You recognized the bent tip. Why did the smith tip the whole bucket? |

[The seven studies](zy-cinematic-realism/references/motion-cases.md) document decisions on 13 earlier clips in written notes. The proposed revisions await new renders. The full notes and both exercises below are in Chinese.

**[Nocturne 07 · First-frame and motion prompts for a 15-second take](docs/examples/v3-motion/README.md)** · [45-second chase breakdown](docs/v3-motion.md)

<a id="core-workflows"></a>
<a id="use-cases"></a>
<a id="advanced"></a>
<a id="asset-pack"></a>
<a id="continuity"></a>
<a id="prompt-doctor"></a>

## Choose a starting point

| You have | Try asking | Guide |
| --- | --- | --- |
| A script | Find the turn in their relationship. Develop just the setting. | [Story](zy-cinematic-realism/references/story-visual-development.md) |
| Two references | Use the first for color and the second for framing. | [Decode](zy-cinematic-realism/references/dream-decode.md) |
| A first frame | I only have start and end slots. Describe the eye movement in words. | [Frames](zy-cinematic-realism/references/first-frame.md) · [Shots](zy-cinematic-realism/references/motion-director.md) |
| Approved artwork | Plan a reverse shot. Add only the missing references. | [Assets](zy-cinematic-realism/references/asset-pack.md) · [Continuity](zy-cinematic-realism/references/continuity-cards.md) |
| Two takes | Align the cue strikes. Is either take ready for HD? | [Review](zy-cinematic-realism/references/motion-review.md) |
| One issue | Keep the face and framing. Fix only the bright background. | [Repair](zy-cinematic-realism/references/result-repair.md) |

<a id="historical-director-comparison"></a>
<a id="director-method"></a>
<a id="creative-grammar"></a>

<details>
<summary><strong>Inside the evidence room · Six camera positions</strong></summary>

<p><a href="docs/images/director-style-comparison/baseline.webp"><img width="49%" src="docs/images/director-style-comparison/baseline.webp" alt="Baseline. A detective compares a card with a projected face."></a> <a href="docs/images/director-style-comparison/wong-kar-wai.webp"><img width="49%" src="docs/images/director-style-comparison/wong-kar-wai.webp" alt="Wong Kar-wai reference. A door frame and glass partly obscure the detective."></a></p>

On the left we see what the detective is comparing. On the right we watch through glass, as if standing outside the door. [All six views and prompts](docs/director-style-comparison.md) come from the v1.2 comparison.

Choose a subtle, clear or strong influence while retaining locked action and camera positions. [38 directors](zy-cinematic-realism/references/directors/index.md) · [How strength works](zy-cinematic-realism/references/director-routing.md)

</details>

<a id="model-router"></a>

**Image prompts**　Midjourney V9, GPT Image 2.5, Seedream 5.5 and Nano Banana. Explicit requests can target GPT Image 2, Seedream 5.0 Pro or Midjourney V8.2 editing.

**Video prompts**　[Kling 4.5 Preview](zy-cinematic-realism/references/models/kling-45.md) and model-neutral shot plans. Render in your chosen tool. Available timing, aspect ratio and input slots depend on its interface.

<details>
<summary><strong>Photography, visual references and continuity</strong></summary>

- **Photography** · [Quick start](docs/v2.7-quick-start.md) · [Capture Design](docs/capture-design.md) · [53 camera terms](zy-cinematic-realism/references/camera-language-dictionary.md) · [Equipment](zy-cinematic-realism/references/equipment-library.md) · [Film shots](zy-cinematic-realism/references/cinema-shot-library.md)
- **Examples** · [Snowy Western](docs/v2.7-camera-arsenal-snow-western.md) · [Observatory prompts and Jury JSON](docs/v2.7-style-output-case.md) · [Walkthrough](docs/v2.7-video-tutorial.md) · [Late-night apartment](docs/images/scene-private-aftermath.webp) · [Gallery](docs/visual-guide_EN.md)
- **Switch tools or continue a project** · [Routing](zy-cinematic-realism/references/model-routing.md) · [Compiler](zy-cinematic-realism/references/prompt-compiler.md) · [Handoff](zy-cinematic-realism/references/project-handoff.md)

</details>

<a id="install-codex"></a>
<a id="use-chatgpt"></a>
<a id="install"></a>

## Install or upgrade

**[Download the v3.0.0 ZIP](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)** · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256) · [Release notes](RELEASE_NOTES.md#release-notes-en)

- **ChatGPT**　[Upload the ZIP](docs/getting-started_EN.md#use-chatgpt) if your interface offers Skills. Otherwise try the [standalone chat starter](docs/chat-starter-en.md).
- **Codex**　Follow the [installation guide](docs/getting-started_EN.md#install-codex) to import the [complete folder](https://github.com/popopo-99/zy-cinematic-realism/tree/main/zy-cinematic-realism).

Stable and beta editions share `$zy-cinematic-realism`. Back up the old folder, replace it completely and reload. Copying just the entry file leaves out the cases and reference library.

<a id="repository-structure"></a>
<a id="validation"></a>

<details>
<summary>Validation and history</summary>

Automated checks cover versions, links, package contents and checksums. Each study identifies its original context. Manual test briefs support independent review of the generated work.

[3.0](RELEASE_NOTES.md#release-notes-en) · [2.7](RELEASE_NOTES.md#release-notes-v27-en) · [2.6](docs/validation-v2.6.md) · [2.5](docs/validation-v2.5.md) · [2.4](docs/validation-v2.4.md) · [Manual tests](zy-cinematic-realism/tests/manual-regression.md) · [Changelog](CHANGELOG.md)

</details>

<a id="community"></a>
<a id="license"></a>

---

**Dream Director · ZY / popopo-99**　Thanks to [Jury](docs/capture-design-credits.md) for the photography workflow and equipment research, and to [everyone who tested and contributed](docs/community.md).

Licensed under [CC BY-NC 4.0](LICENSE). Credit the author and source when sharing adaptations. Commercial use or resale requires separate permission. Generated prompts and works do not automatically belong to the project author.

[Licensing and contact](docs/licensing.md) · [NOTICE](NOTICE.md) · [Report an issue](https://github.com/popopo-99/zy-cinematic-realism/issues) · [Back to top ↑](#top)
