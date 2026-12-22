<a id="top"></a>

<picture>
  <source media="(max-width: 768px)" srcset="docs/brand/dream-director-mobile.webp">
  <img width="100%" src="docs/brand/dream-director-desktop.webp" alt="造梦师 Dream Director v3.0，蓝青色光立方中的 DD 标志。Break the Dream · Build it Better">
</picture>

我是 ZY，做设计，也拍动画。**造梦师 Dream Director** 是我写给 ChatGPT 和 Codex 的一个 Skill。我会把草图、分镜、没拍好的片段发给它，一起琢磨下一镜怎么拍。你也可以拿自己的图试试。

**[下载 3.0](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)**　[安装](#install)　[免安装试用](docs/chat-starter-zh.md)　[English](README_EN.md)

<a id="motion"></a>

## 第七号夜曲

维克托买了一幅画。我想让他在自己的收藏室里，慢慢变成画里的人。

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/films/frames/night-panther-portrait.webp">
    <img width="100%" src="docs/films/watch/night-panther-portrait.webp" alt="维克托仰头看画，金色画框里的黑豹低头望向他。">
  </picture>
</p>

**00:50**　维克托看着画框里的黑豹。

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/films/frames/night-panther-standoff.webp">
    <img width="100%" src="docs/films/watch/night-panther-standoff.webp" alt="镜头贴着黑豹的前爪，碎玻璃另一头是退到窗边的维克托。">
  </picture>
</p>

**01:32**　再看窗框，里面是维克托。

我会把这两个镜头发给造梦师，问它一个问题。

> 黑豹已经进屋了。我想让观众比维克托早几秒发现它。中间只能加一镜，你会怎么拍？

**[看我拍的那一镜 →](docs/films/nocturne.md)**

## 短片与拍摄笔记

<table>
<tr>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/watching.md"><img width="100%" src="docs/films/frames/watching-6_1.webp" alt="眼睛转过去时，列车已经走远。"><br><sub><strong>目送</strong></sub></a><br>
    <sub>视线错位</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/shared-breath.md"><img width="100%" src="docs/films/watch/yawn.webp" alt="车里的哈欠传给窗外的机械巨人。"><br><sub><strong>共呼吸</strong></sub></a><br>
    <sub>反应节奏</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/shooting-stars.md"><img width="98.53%" src="docs/films/frames/christmas-16_5.webp" alt="女孩望着树顶那颗有一个歪角的星星。"><br><sub><strong>流星的由来</strong></sub></a><br>
    <sub>道具伏笔</sub>
  </td>
</tr>
<tr>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/no-record.md"><img width="100%" src="docs/films/frames/no-record-hand-14_9.webp" alt="读报的人没动，影子跑了。"><br><sub><strong>查无此人</strong></sub></a><br>
    <sub>影子叙事</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/white-dove.md"><img width="100%" src="docs/films/frames/white-dove-13_25.webp" alt="白鸽飞散，露出人的轮廓。"><br><sub><strong>白鸽</strong></sub></a><br>
    <sub>负形构图</sub>
  </td>
  <td width="33%" align="center" valign="top">
    <a href="docs/films/billiards.md"><img width="100%" src="docs/films/frames/billiards-aim-3_75.webp" alt="视线沿着吊灯落在白球上。"><br><sub><strong>台球</strong></sub></a><br>
    <sub>循环剪辑</sub>
  </td>
</tr>
</table>

<a id="quick-start"></a>
<a id="input-card"></a>
<a id="model-comparison"></a>

## 拿两张图试一次

我喜欢左图里骑士和黑马挨得那么近，也喜欢右图的浪。麻烦的是，一说「把两张合起来」，骑士很容易跟着往后仰。

<p align="center">
  <a href="docs/images/v2/model-compiler-midjourney.webp"><img width="49%" src="docs/images/v2/model-compiler-midjourney.webp" alt="图一，Midjourney。戴银色面甲的骑士站在黑马身旁。"></a>
  <a href="docs/images/v2/model-compiler-nano-banana.webp"><img width="49.3%" src="docs/images/v2/model-compiler-nano-banana.webp" alt="图二，Nano Banana。海浪从骑士肩后炸开，水珠在逆光里散开。"></a>
</p>

把两张图从左到右发给造梦师，试试这段话。

```text
$zy-cinematic-realism
按第一张的站姿，骑士站直。
面甲和马头之间只留一线天。
第二张只借浪花。
让浪花从她肩后打上来。
请写竖版提示词。
我用 Midjourney V9。
```

[打开左图](docs/images/v2/model-compiler-midjourney.webp) · [打开右图](docs/images/v2/model-compiler-nano-banana.webp) · [模型对照](docs/model-comparison.md)

<a id="showcase"></a>
<a id="dream-decode"></a>
<a id="story-to-frame"></a>

<details>
<summary><strong>再试两题 · 车窗与舞池</strong></summary>

### 两个人都没回头，怎么让他们对视？

[![雨夜公交，冷绿顶灯下，两个男人隔着空座坐在过道两侧。](docs/brand/night-bus.webp)](docs/images/hero-night-bus.png)

审讯失败。两名侦探坐末班车回家，谁也没开口。车窗上闪过一道光。

<strong>拿这张原图做一个 8 秒长镜头</strong>

把[夜班车原图](docs/images/hero-night-bus.png)作为唯一首帧，附上这段要求。

```text
$zy-cinematic-realism
8 秒，一镜到底。
机位留在后排。
两个人都不回头。
车驶过路灯。
右侧车窗映出两张脸。
两人在倒影里对视，停一拍。
路灯远去，窗上只剩雨痕。
保留冷绿顶灯和大片暗部。
只给可灵 4.5 提示词。
```

生成后静音看一次。如果两道目光一闪就过去，只延长倒影停留的时间。

**只借车厢的光，换成凌晨的修表铺**

```text
$zy-cinematic-realism
只借原图的冷暖和暗部，
保留玻璃反光。
凌晨，修表师在工作台前
合上怀表。
胸像中景。
手和表盖上留一点暖光。
去掉公交、侦探和原服装。
只要提示词。
我用 Midjourney V9。
```

[参考原图](docs/images/hero-night-bus.webp)　[拆解五条视觉规律](docs/dream-decode-example.md)　[解梦卡](zy-cinematic-realism/references/decode-card.md)

### 看到第二张，领舞的人换了

[![三等舱舞会的三张概念图。她先跟着跳，转身拉他走，最后两人在桌边相视而笑。](docs/brand/dance.webp)](docs/titanic-story-to-frame.md)

只看两人交握的手。第一张，他带着她跳。第二张，她先迈步，回头拉他跟上。到了桌边，两个人靠在一起笑了。

[《泰坦尼克号》剧本练习与原图](docs/titanic-story-to-frame.md)　[原创故事《最后一张照片》](docs/last-photo-art-development.md)　[《末班证词》反打](docs/last-bus-testimony-asset-pack.md)

</details>

<a id="install-codex"></a>
<a id="use-chatgpt"></a>
<a id="install"></a>

## 安装与升级

**[安装包 v3.0.0](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)** · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256) · [版本说明](RELEASE_NOTES.md)

- **ChatGPT**　有 Skills 入口就[上传 ZIP](docs/getting-started.md#use-chatgpt)。找不到入口，可以先用[免安装版](docs/chat-starter-zh.md)。
- **Codex**　按[安装教程](docs/getting-started.md#install-codex)导入[整个目录](https://github.com/popopo-99/zy-cinematic-realism/tree/main/zy-cinematic-realism)。

<details>
<summary>已经装过旧版或 Beta？</summary>

几个版本共用 `$zy-cinematic-realism` 这个名字。先备份旧目录，再换掉整个文件夹。重新加载后检查版本号。只换入口文件会漏掉案例和参考库。

</details>

<a id="advanced"></a>
<a id="core-workflows"></a>
<a id="use-cases"></a>
<a id="asset-pack"></a>
<a id="continuity"></a>
<a id="prompt-doctor"></a>

## 拍片手记与工具

[横版追逐戏](docs/v3-motion.md) · [竖屏长镜头](docs/examples/v3-motion/README.md) · [七部短片](zy-cinematic-realism/references/motion-cases.md)

<details>
<summary><strong>分镜、人物连续性和改片</strong></summary>

- **开拍前**　[从剧本挑画面](zy-cinematic-realism/references/story-visual-development.md) · [拆参考图](zy-cinematic-realism/references/dream-decode.md) · [选首帧](zy-cinematic-realism/references/first-frame.md) · [写分镜](zy-cinematic-realism/references/motion-director.md)
- **换个角度拍同一个人**　[准备人物和道具图](zy-cinematic-realism/references/asset-pack.md) · [把前一镜的细节带过来](zy-cinematic-realism/references/continuity-cards.md)
- **拿到第一版以后**　[比较两条样片](zy-cinematic-realism/references/motion-review.md) · [只改出问题的地方](zy-cinematic-realism/references/result-repair.md)

</details>

<a id="historical-director-comparison"></a>
<a id="director-method"></a>
<a id="creative-grammar"></a>

<details>
<summary><strong>同一间证据室的六种拍法</strong></summary>

<p><a href="docs/images/director-style-comparison/baseline.webp"><img width="49%" src="docs/images/director-style-comparison/baseline.webp" alt="基准构图，侦探举着员工卡比对墙上投影"></a> <a href="docs/images/director-style-comparison/wong-kar-wai.webp"><img width="49%" src="docs/images/director-style-comparison/wong-kar-wai.webp" alt="王家卫方法参考，门框和玻璃遮住侦探的一部分"></a></p>

左边先看清侦探在比对什么，右边隔着玻璃看他，更像有人在门外目睹这一刻。[六种视角与完整提示词](docs/director-style-comparison.md) 来自 v1.2 的同场景对照。

如果只想借一点光影，记得说清楚动作和机位要留着。[38 位导演索引](zy-cinematic-realism/references/directors/index.md) · [参考强度](zy-cinematic-realism/references/director-routing.md)

</details>

<a id="model-router"></a>

<details>
<summary><strong>支持哪些图像和视频模型？</strong></summary>

**图像**　Midjourney V9、GPT Image 2.5、Seedream 5.5、Nano Banana。可按需指定 GPT Image 2、Seedream 5.0 Pro 或 Midjourney V8.2 编辑流程。

**视频**　[可灵 4.5 Preview](zy-cinematic-realism/references/models/kling-45.md) 和通用分镜。造梦师交付方案和提示词，生成在你选择的工具中进行。可用时长、画幅和输入位置以实际界面为准。

</details>

<details>
<summary><strong>摄影、画风迁移和连续创作资料库</strong></summary>

- **摄影设定**　[口语上手](docs/v2.7-quick-start.md) · [摄影指南](docs/capture-design.md) · [53 项摄影语言](zy-cinematic-realism/references/camera-language-dictionary.md) · [器材库](zy-cinematic-realism/references/equipment-library.md) · [电影镜头](zy-cinematic-realism/references/cinema-shot-library.md)
- **创作案例**　[雪地西部片选型](docs/v2.7-camera-arsenal-snow-western.md) · [天文台的普通提示词和 Jury JSON](docs/v2.7-style-output-case.md) · [操作演示](docs/v2.7-video-tutorial.md) · [深夜公寓](docs/images/scene-private-aftermath.webp) · [历史作品](docs/visual-guide.md)
- **换模型或继续项目**　[模型选择](zy-cinematic-realism/references/model-routing.md) · [提示词编译](zy-cinematic-realism/references/prompt-compiler.md) · [跨对话交接](zy-cinematic-realism/references/project-handoff.md)

</details>

<a id="repository-structure"></a>
<a id="validation"></a>

<details>
<summary><strong>验证范围与版本历史</strong></summary>

自动检查覆盖版本、资源引用、安装包内容和校验值。作品来自各自标注的创作阶段。人工回归题用于复测，画质与叙事需要查看实际输出。

[3.0](RELEASE_NOTES.md#validation-scope) · [2.7](RELEASE_NOTES.md#validation-v27) · [2.6](docs/validation-v2.6.md) · [2.5](docs/validation-v2.5.md) · [2.4](docs/validation-v2.4.md) · [回归题](zy-cinematic-realism/tests/manual-regression.md) · [全部更新](CHANGELOG.md)

</details>

<a id="community"></a>
<a id="license"></a>

---

**造梦师 · ZY / popopo-99**　感谢 [Jury](docs/capture-design-credits.md) 对摄影设定和器材研究的贡献，也感谢[参与创作与测试的朋友](docs/community.md)。

项目采用 [CC BY-NC 4.0](LICENSE)。改编分享请保留署名与来源，商业使用或重新打包售卖需另获授权。生成的提示词与作品不自动归项目作者所有。

[授权](docs/licensing.md) · [NOTICE](NOTICE.md) · [反馈问题](https://github.com/popopo-99/zy-cinematic-realism/issues) · [回顶部 ↑](#top)
