# 第一次用造梦师

想先看看它能帮你做什么？打开[聊天版](chat-starter-zh.md)，把里面的文字贴进对话，再试试下面这个镜头。只要看图和改提示词，暂时用不上生成积分。

[安装到 ChatGPT](#use-chatgpt)　·　[安装到 Codex](#install-codex)　·　[English](getting-started_EN.md)

## 我拍了一条没法用的片子

<p align="center">
  <a href="films/frames/watching-0.webp"><img width="32%" src="films/frames/watching-0.webp" alt="开场，三格分镜同时出现"></a>
  <a href="films/frames/watching-6_1.webp"><img width="32%" src="films/frames/watching-6_1.webp" alt="6.1 秒，远处睁眼，近处闭眼"></a>
  <a href="films/frames/watching-9_7.webp"><img width="32%" src="films/frames/watching-9_7.webp" alt="9.7 秒，近处眼睛转动，车已出画"></a>
</p>

这是[《目送》的 15 秒样片](films/watching.md)。我想让一座城市目送末班车，开场却蹦出了整张分镜表。把上面三张截图依次发到能看图的对话里，附上这几句。

```text
我想让巨脸看着末班车开过去。
这是开场、第 6.1 秒和第 9.7 秒的截图。
剪掉开头一秒能救吗？
我只能传首帧和尾帧。帮我选开场画面，
再写一句话，交代眼睛什么时候动。
```

对照原片看看。第一秒剪得掉，眼睛转晚了这件事还在。下一次可以用一张铺满画面的列车图开场，接着写「车头经过鼻梁，最近的眼睛睁开，视线跟着还在画里的车尾往右走。」

## 装完整的 3.0

**[下载 v3.0.0 安装包](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)**　·　[SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256)　·　[更新说明](../RELEASE_NOTES.md)

聊天版适合先试一张图。要用完整的导演库、模型说明和[七部片子的笔记](../zy-cinematic-realism/references/motion-cases.md)，下载上面带版本号的 ZIP。样片放在[GitHub 的短片区](../README.md#motion)，不用跟着安装包一起下载。

<a id="use-chatgpt"></a>

### 在 ChatGPT 里用

如果你的界面提供 Skills 上传功能，打开 **Plugins → Skills → Create → Upload from your computer**。上传整个 ZIP，等安装完成后，在新对话里输入 `$zy-cinematic-realism`。找不到上传入口也可以继续用[聊天版](chat-starter-zh.md)。[查看 ChatGPT 说明](https://help.openai.com/en/articles/20001066)

<a id="install-codex"></a>

### 在 Codex 里用

把下面这段发给 Codex，可以直接从 GitHub 安装。

```text
请用 $skill-installer 安装这个项目里的 Skill。
https://github.com/popopo-99/zy-cinematic-realism
分支 main，目录 zy-cinematic-realism。
```

<details>
<summary>手动安装、升级和回退</summary>

解压后把整个 `zy-cinematic-realism` 文件夹放到下面任意一个位置。只复制 `SKILL.md` 会漏掉参考资料。

- Windows　`%USERPROFILE%\.agents\skills\zy-cinematic-realism`
- macOS / Linux　`$HOME/.agents/skills/zy-cinematic-realism`
- 只在当前项目使用　`.agents/skills/zy-cinematic-realism`

升级前，把旧目录备份到 Skills 目录以外，再整体替换。重新加载后，打开文件夹里的 `SKILL.md`，检查 `Public edition` 是否为 `v3.0.0`。如果找不到，先排除套了两层同名文件夹的情况，再重启 Codex。

回退可以恢复备份，也可以装回 [2.7](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.7.0) 或[测试版](beta.md)。[Codex 安装说明](https://learn.chatgpt.com/docs/build-skills)

</details>

## 装好以后试这一句

```text
请用 $zy-cinematic-realism 翻一下《目送》的笔记。
车和眼睛要在什么时候同时出现在画面里？
只改这一句，先别生成视频。
```

如果回答里提到了末班车还在画面里时眼睛就得动，你可以接着换自己的镜头试试。

## 换成你自己的故事

贴一小段剧本，说说你卡在哪里。比如「这里两个人一直在跳舞，你帮我挑一张能看出她开始主动的画面」。[舞会的三张图](titanic-story-to-frame.md)里，第二张是她先迈步，回头拉他。

[![舞会的三个瞬间](brand/dance.webp)](titanic-story-to-frame.md)

要继续画，就补一句「给我这一个瞬间的 Midjourney V9 提示词」。换对话时，带上选中的图和[项目交接卡](../zy-cinematic-realism/references/project-handoff.md)，特别是还要出现的角色。

<details>
<summary>需要把想法写下来时，用这张小抄</summary>

```text
故事发生在哪里，刚才出了什么事？
谁在做什么，观众从哪儿看？
参考图里，哪一点一定要保留？
我这次要一张图、一段分镜，还是一条提示词？
准备在哪个模型里跑？
```

</details>

[看《最后一张照片》的场景设计](last-photo-art-development.md)　·　[给《末班证词》补反打](last-bus-testimony-asset-pack.md)　·　[回到首页](../README.md)
