# Your first shot with Dream Director

To try it before installing, paste the [chat starter](chat-starter-en.md) into a conversation. You can work through the shot below without rendering a video.

[ChatGPT](#use-chatgpt) · [Codex](#install-codex) · [中文](getting-started.md)

## Start with a shot that went wrong

<p align="center">
  <a href="films/frames/watching-0.webp"><img width="32%" src="films/frames/watching-0.webp" alt="Opening frame with all three panels"></a>
  <a href="films/frames/watching-6_1.webp"><img width="32%" src="films/frames/watching-6_1.webp" alt="6.1s, the distant eye opens first"></a>
  <a href="films/frames/watching-9_7.webp"><img width="32%" src="films/frames/watching-9_7.webp" alt="9.7s, the near eye turns after the train has left"></a>
</p>

These frames come from [Watching It Go](films/watching_EN.md). I wanted the city to watch the last train leave. The entire storyboard showed up on screen. Open each still, then attach all three in order to a chat that accepts images.

```text
I want the giant faces to follow the last train.
Here are my opening frame and two stills at 6.1s and 9.7s.
Will trimming the first second save it?
I can only supply a start and end frame.
Suggest an opening shot and one line for when the eye moves.
```

Compare the answer with the clip. Trimming removes the panels, but the glance still lands too late. I’d start with one full-frame view of the train and write “As the engine passes the bridge of the nose, the nearest eye opens and tracks the last carriage while it’s still in frame.”

## Install the full skill

**[Download v3.0.0](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)** · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256) · [Release notes](../RELEASE_NOTES.md#release-notes-en)

The chat starter covers the basics. The versioned ZIP includes the director library, model guides and [notes on all seven films](../zy-cinematic-realism/references/motion-cases.md). The [videos stay on GitHub](../README_EN.md#motion) to keep the installer small.

<a id="use-chatgpt"></a>

### In ChatGPT

If your workspace offers skill uploads, open **Plugins → Skills → Create → Upload from your computer**. Upload the complete ZIP. Once installation finishes, enter `$zy-cinematic-realism` in a fresh chat. If there’s no upload option, use the [chat starter](chat-starter-en.md). [ChatGPT help](https://help.openai.com/en/articles/20001066)

<a id="install-codex"></a>

### In Codex

Ask Codex to install the skill from GitHub.

```text
Use $skill-installer to install the skill from
https://github.com/popopo-99/zy-cinematic-realism
Branch main, folder zy-cinematic-realism.
```

<details>
<summary>Manual installation, upgrades and rollback</summary>

Extract the ZIP. Put the whole `zy-cinematic-realism` folder in one location below. Copying only `SKILL.md` leaves out the reference files.

- Windows　`%USERPROFILE%\.agents\skills\zy-cinematic-realism`
- macOS / Linux　`$HOME/.agents/skills/zy-cinematic-realism`
- Project only　`.agents/skills/zy-cinematic-realism`

Before upgrading, move a backup outside the skills directory and replace the entire folder. Reload, then check that `SKILL.md` lists `v3.0.0` as the public edition. If the skill is missing, look for two nested folders with the same name and restart Codex.

To roll back, restore your backup or reinstall [2.7](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.7.0) or a [beta](beta.md). [Codex installation guide](https://learn.chatgpt.com/docs/build-skills)

</details>

## Check your installation

```text
Use $zy-cinematic-realism and read the notes on Watching It Go (目送).
When do the eye and the train need to share the frame?
Rewrite just that line. Hold off on rendering.
```

Look for an answer that has the eye move while the train is still visible. Now try it with a shot of your own.

## Bring your own story

Paste a passage and tell Dream Director where you’re stuck. Try “They’re dancing the whole time. Which frame would show her taking the lead?” In [the dance study](titanic-story-to-frame.md) she steps ahead and pulls him along in frame two.

[![Three moments on the dance floor](brand/dance.webp)](titanic-story-to-frame.md)

When you’re ready, ask for a Midjourney V9 prompt for that single moment. In a new conversation, attach the selected images again along with your [project notes](../zy-cinematic-realism/references/project-handoff.md), especially for recurring characters.

<details>
<summary>An optional brief for your next shot</summary>

```text
Where are we and what just happened?
Who is doing what, and where are we watching from?
Which reference detail needs to stay?
Do I want a single image, a shot list or a prompt?
Which model will I use?
```

</details>

[The Last Photograph](last-photo-art-development.md) · [Planning a reverse angle](last-bus-testimony-asset-pack.md) · [Home](../README_EN.md)
