<a id="top"></a>

<picture>
  <source media="(max-width: 768px)" srcset="docs/brand/dream-director-mobile.webp">
  <img width="100%" src="docs/brand/dream-director-desktop.webp" alt="Dream Director v3.0. The DD mark inside a glowing blue and mint cube. Break the Dream · Build it Better">
</picture>

I’m ZY, a designer and animator. I built **Dream Director** for ChatGPT and Codex. I bring it sketches, storyboards and rough cuts when I’m stuck on the next shot. Try it with a frame of your own.

**[Download 3.0](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)**　[Install](#install)　[Try in chat](docs/chat-starter-en.md)　[中文](README.md)

<a id="motion"></a>

## Nocturne 07

Victor buys a painting. By the end of this scene in his private gallery, I wanted him inside the frame.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/films/frames/night-panther-portrait.webp">
    <img width="100%" src="docs/films/watch/night-panther-portrait.webp" alt="Victor looks up at a black panther in a gilt frame.">
  </picture>
</p>

**00:50**　Victor looks up at the panther. A gilt frame holds it in place.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/films/frames/night-panther-standoff.webp">
    <img width="100%" src="docs/films/watch/night-panther-standoff.webp" alt="Beyond the panther’s paw and the broken glass, Victor backs up against the window.">
  </picture>
</p>

**01:32**　Look to the right again. The window frames Victor now.

Here’s the editing question I’d send Dream Director with these two shots.

> I want the audience to spot the panther in the room a few seconds before Victor does. I have room for one more shot. Where would you hide the panther?

**[See the shot I used →](docs/films/nocturne_EN.md)**

## Shorts and production notes

<table>
<tr>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/watching_EN.md"><img width="100%" src="docs/films/frames/watching-6_1.webp" alt="A late glance misses the train."><br><sub><strong>Watching It Go</strong></sub></a><br>
    <sub>Eyelines</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/shared-breath_EN.md"><img width="100%" src="docs/films/watch/yawn.webp" alt="A yawn passes from the train to a metal giant."><br><sub><strong>Shared Breath</strong></sub></a><br>
    <sub>Timing</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/shooting-stars_EN.md"><img width="98.53%" src="docs/films/frames/christmas-16_5.webp" alt="Where Shooting Stars Come From. A girl smiles at the crooked star on the tree."><br><sub><strong>Shooting Stars</strong></sub></a><br>
    <sub>The star</sub>
  </td>
</tr>
<tr>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/no-record_EN.md"><img width="100%" src="docs/films/frames/no-record-hand-14_9.webp" alt="A man keeps reading while his shadow runs away."><br><sub><strong>No Record Found</strong></sub></a><br>
    <sub>Shadows</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/white-dove_EN.md"><img width="100%" src="docs/films/frames/white-dove-13_25.webp" alt="A flock of doves outlines a man."><br><sub><strong>White Dove</strong></sub></a><br>
    <sub>Silhouette</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/billiards_EN.md"><img width="100%" src="docs/films/frames/billiards-aim-3_75.webp" alt="A row of lights leads the eye to the cue ball."><br><sub><strong>Billiards</strong></sub></a><br>
    <sub>Looping</sub>
  </td>
</tr>
</table>

<a id="quick-start"></a>
<a id="input-card"></a>
<a id="model-comparison"></a>

## Try it with two references

I want the rider as close to the horse as she is on the left, with the spray from the right. Ask for both at once and she tends to lean back with the wave.

<p align="center">
  <a href="docs/images/v2/model-compiler-midjourney.webp"><img width="49%" src="docs/images/v2/model-compiler-midjourney.webp" alt="Image 1, Midjourney. A rider in a silver mask stands beside a black horse."></a>
  <a href="docs/images/v2/model-compiler-nano-banana.webp"><img width="49.3%" src="docs/images/v2/model-compiler-nano-banana.webp" alt="Image 2, Nano Banana. A wave breaks behind the rider’s shoulder, scattering backlit spray."></a>
</p>

Attach the two frames in order. The detail I’d call out is **the sliver of sky between the mask and the horse**.

```text
$zy-cinematic-realism
Keep the rider upright
as in image one.
Leave a sliver of sky
between her mask and
the horse’s head.
From image two, take
only the spray behind
her shoulder.
One portrait prompt
for Midjourney V9.
```

[Left image](docs/images/v2/model-compiler-midjourney.webp) · [Right image](docs/images/v2/model-compiler-nano-banana.webp) · [Compare the models](docs/model-comparison.md)

<a id="showcase"></a>
<a id="dream-decode"></a>
<a id="story-to-frame"></a>

<details>
<summary><strong>Two more exercises · Reflections on a bus and a change of lead</strong></summary>

### Can their eyes meet if neither man turns?

[![Two detectives sit apart on a night bus under cool green lights.](docs/brand/night-bus.webp)](docs/images/hero-night-bus.png)

The interrogation went badly. On the last bus home neither detective speaks. A light passes across the window.

<strong>Try an eight-second take with this still</strong>

Attach the [night bus](docs/images/hero-night-bus.png) as the only opening frame.

```text
$zy-cinematic-realism
Eight seconds, one take
from the back row.
Neither man turns.
A streetlight passes.
Two faces appear in
the right window.
Their eyes meet there.
Hold for one beat.
The light fades.
Only rain streaks remain.
Keep the deep shadows
and cool green lighting.
Kling 4.5 prompt only.
```

Watch once on mute. If you miss the exchange, lengthen just the reflection.

**Take the light into a watch repair shop**

```text
$zy-cinematic-realism
Borrow just the colors,
shadows and reflections.
Before dawn, a watchmaker
closes a pocket watch.
Chest-up. Keep warm light
on the hand and lid.
Leave the bus, detectives
and clothes behind.
Midjourney V9 prompt.
```

[Reference](docs/images/hero-night-bus.webp) · [Five visual rules](docs/dream-decode-example.md) · [Decode Card](zy-cinematic-realism/references/decode-card.md)

### By the second frame, she leads

[![Three dance concepts. She follows, takes the lead and shares a laugh.](docs/brand/dance.webp)](docs/titanic-story-to-frame.md)

Watch their hands. He leads in the first frame. In the second, she steps ahead and pulls him along. By the time they reach the table, they’re laughing together.

[*Titanic* screenplay exercise and stills](docs/titanic-story-to-frame.md) · [The Last Photograph](docs/last-photo-art-development.md) · [Last Bus Testimony, the reverse shot](docs/last-bus-testimony-asset-pack.md)

</details>

<a id="install-codex"></a>
<a id="use-chatgpt"></a>
<a id="install"></a>

## Install or upgrade

**[v3.0.0 ZIP](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)** · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256) · [Release notes](RELEASE_NOTES.md#release-notes-en)

- **ChatGPT**　[Upload the full ZIP](docs/getting-started_EN.md#use-chatgpt) if you have Skills. You can also [try it in a chat](docs/chat-starter-en.md).
- **Codex**　Import the whole [zy-cinematic-realism folder](https://github.com/popopo-99/zy-cinematic-realism/tree/main/zy-cinematic-realism) using the [install guide](docs/getting-started_EN.md#install-codex).

<details>
<summary>Upgrading from a beta or an earlier release?</summary>

All editions use `$zy-cinematic-realism`. Back up the old folder, replace the entire folder and reload. Check the version. Replacing just the entry file leaves out the cases and reference library.

</details>

<a id="advanced"></a>
<a id="core-workflows"></a>
<a id="use-cases"></a>
<a id="asset-pack"></a>
<a id="continuity"></a>
<a id="prompt-doctor"></a>

## Notes and tools

[45-second chase](docs/v3-motion.md) · [Portrait exercise](docs/examples/v3-motion/README.md) · [Notes on all seven films](zy-cinematic-realism/references/motion-cases.md) (in Chinese)

<details>
<summary><strong>Shot planning, continuity and revisions</strong></summary>

- **Before the shoot** · [Scenes from a script](zy-cinematic-realism/references/story-visual-development.md) · [Reading a reference](zy-cinematic-realism/references/dream-decode.md) · [Opening frames](zy-cinematic-realism/references/first-frame.md) · [Shot planning](zy-cinematic-realism/references/motion-director.md)
- **Another angle on the same character** · [Cast and prop sheets](zy-cinematic-realism/references/asset-pack.md) · [Continuity](zy-cinematic-realism/references/continuity-cards.md)
- **After the first render** · [Compare takes](zy-cinematic-realism/references/motion-review.md) · [Fix a detail](zy-cinematic-realism/references/result-repair.md)

</details>

<a id="historical-director-comparison"></a>
<a id="director-method"></a>
<a id="creative-grammar"></a>

<details>
<summary><strong>Inside the evidence room · Six camera positions</strong></summary>

<p><a href="docs/images/director-style-comparison/baseline.webp"><img width="49%" src="docs/images/director-style-comparison/baseline.webp" alt="Baseline. A detective compares a card with a projected face."></a> <a href="docs/images/director-style-comparison/wong-kar-wai.webp"><img width="49%" src="docs/images/director-style-comparison/wong-kar-wai.webp" alt="Wong Kar-wai reference. A door frame and glass partly obscure the detective."></a></p>

On the left we see what the detective is comparing. On the right we watch through glass, as if standing outside the door. [All six views and prompts](docs/director-style-comparison.md) come from the v1.2 comparison.

If you only want the lighting, tell it to keep the blocking and camera position. [38 directors](zy-cinematic-realism/references/directors/index.md) · [How strength works](zy-cinematic-realism/references/director-routing.md)

</details>

<a id="model-router"></a>

<details>
<summary><strong>Supported image and video models</strong></summary>

**Image prompts**　Midjourney V9, GPT Image 2.5, Seedream 5.5 and Nano Banana. Explicit requests can target GPT Image 2, Seedream 5.0 Pro or Midjourney V8.2 editing.

**Video prompts**　[Kling 4.5 Preview](zy-cinematic-realism/references/models/kling-45.md) and model-neutral shot plans. Render in your chosen tool. Available timing, aspect ratio and input slots depend on its interface.

</details>

<details>
<summary><strong>Photography, visual references and continuity</strong></summary>

- **Photography** · [Quick start](docs/v2.7-quick-start.md) · [Capture Design](docs/capture-design.md) · [53 camera terms](zy-cinematic-realism/references/camera-language-dictionary.md) · [Equipment](zy-cinematic-realism/references/equipment-library.md) · [Film shots](zy-cinematic-realism/references/cinema-shot-library.md)
- **Examples** · [Snowy Western](docs/v2.7-camera-arsenal-snow-western.md) · [Observatory prompts and Jury JSON](docs/v2.7-style-output-case.md) · [Walkthrough](docs/v2.7-video-tutorial.md) · [Late-night apartment](docs/images/scene-private-aftermath.webp) · [Gallery](docs/visual-guide_EN.md)
- **Switch tools or continue a project** · [Routing](zy-cinematic-realism/references/model-routing.md) · [Compiler](zy-cinematic-realism/references/prompt-compiler.md) · [Handoff](zy-cinematic-realism/references/project-handoff.md)

</details>

<a id="repository-structure"></a>
<a id="validation"></a>

<details>
<summary><strong>Validation and history</strong></summary>

Automated checks cover versions, links, package contents and checksums. Each study identifies its original context. Manual test briefs support independent review of the generated work.

[3.0](RELEASE_NOTES.md#release-notes-en) · [2.7](RELEASE_NOTES.md#release-notes-v27-en) · [2.6](docs/validation-v2.6.md) · [2.5](docs/validation-v2.5.md) · [2.4](docs/validation-v2.4.md) · [Manual tests](zy-cinematic-realism/tests/manual-regression.md) · [Changelog](CHANGELOG.md)

</details>

<a id="community"></a>
<a id="license"></a>

---

**Dream Director · ZY / popopo-99**　Thanks to [Jury](docs/capture-design-credits.md) for the photography workflow and equipment research, and to [everyone who tested and contributed](docs/community.md).

Licensed under [CC BY-NC 4.0](LICENSE). Credit the author and source when sharing adaptations. Commercial use or resale requires separate permission. Generated prompts and works do not automatically belong to the project author.

[Licensing and contact](docs/licensing.md) · [NOTICE](NOTICE.md) · [Report an issue](https://github.com/popopo-99/zy-cinematic-realism/issues) · [Back to top ↑](#top)
