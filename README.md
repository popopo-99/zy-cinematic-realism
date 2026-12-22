<a id="top"></a>

<picture>
  <source media="(max-width: 768px)" srcset="docs/brand/dream-director-mobile.webp">
  <img width="100%" src="docs/brand/dream-director-desktop.webp" alt="造梦师 Dream Director v3.0，蓝青色光立方中的 DD 标志。Break the Dream · Build it Better">
</picture>

**造梦师 3.0**　ChatGPT 和 Codex 的视觉创作 Skill。用参考图定画风，写提示词、排分镜、审样片。

**[下载 v3.0.0](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)**　[安装指南](docs/getting-started.md)　[免安装试用](docs/chat-starter-zh.md)　[短片七案](#motion)　[工具库](#advanced)　[English](README_EN.md)

<a id="input-card"></a>
<a id="quick-start"></a>
<a id="model-comparison"></a>

### 留下左图的站姿，借右图的浪

<p align="center">
  <a href="docs/images/v2/model-compiler-midjourney.webp"><img width="49%" src="docs/images/v2/model-compiler-midjourney.webp" alt="图一，Midjourney。戴银色面甲的骑士站在黑马身旁。"></a>
  <a href="docs/images/v2/model-compiler-nano-banana.webp"><img width="49%" src="docs/images/v2/model-compiler-nano-banana.webp" alt="图二，Nano Banana。海浪从骑士肩后炸开，水珠在逆光里散开。"></a>
</p>

先上传[左图（Midjourney）](docs/images/v2/model-compiler-midjourney.webp)定人物和站姿，再上传[右图（Nano Banana）](docs/images/v2/model-compiler-nano-banana.webp)取浪花。把下面这段话和两张原图一起发给造梦师。

```text
请用 $zy-cinematic-realism。
第一张定人物和站姿。骑士贴近黑马，
银色面甲和马头之间只留一线天空。
第二张只取浪花，浪从她肩后炸开。
人和马都站稳，水珠在逆光里散开。
给我一条 Midjourney V9 竖幅提示词。
```

<sub>这道新练习用的是 [v2.0 四模型对照](docs/model-comparison.md)中的两张原图。同组还有 [GPT Image 2](docs/images/v2/model-compiler-gpt-image-2.webp) 和 [Seedream 5.0 Pro](docs/images/v2/model-compiler-seedream-5-pro.webp) 的作品。</sub>

<a id="showcase"></a>
<a id="dream-decode"></a>

### 两个人都没回头，怎么让他们对视？

[![雨夜公交，冷绿顶灯下，两个男人隔着空座坐在过道两侧。](docs/brand/night-bus.webp)](docs/images/hero-night-bus.png)

审讯失败。两名侦探坐末班车回家，谁也没开口。车窗上闪过一道光。

<details>
<summary><strong>拿这张原图做一个 8 秒长镜头</strong></summary>

把[夜班车原图](docs/images/hero-night-bus.png)作为唯一首帧，附上这段要求。

```text
请用 $zy-cinematic-realism。
8 秒，一镜到底。机位留在后排。
两个人都不回头。
车驶过路灯，右侧玻璃上浮出两张脸。
两道目光在倒影里相遇，停一拍。
路灯退到车后，玻璃只剩下雨痕。
保留冷绿顶灯和大片暗部。
只给可灵 4.5 提示词。
```

生成后静音看一次。如果两道目光一闪就过去，只延长倒影停留的时间。

</details>

<details>
<summary>只借车厢的光，换成凌晨的修表铺</summary>

```text
请用 $zy-cinematic-realism。
参考图只管冷暖、暗部和玻璃反射。
凌晨，修表师在工作台前合上怀表。
胸像中景，手和表盖上留一点暖光。
不带入公交、侦探或原来的服装。
给我 Midjourney V9 提示词。
```

[参考原图](docs/images/hero-night-bus.webp)　[拆解五条视觉规律](docs/dream-decode-example.md)　[解梦卡](zy-cinematic-realism/references/decode-card.md)

</details>

<a id="story-to-frame"></a>

### 看到第二张，领舞的人换了

[![三等舱舞会的三张概念图。她先跟着跳，转身拉他走，最后两人在桌边相视而笑。](docs/brand/dance.webp)](docs/titanic-story-to-frame.md)

只看两人交握的手。第一张，他带着她跳。第二张，她先迈步，回头拉他跟上。到了桌边，两个人靠在一起笑了。

[《泰坦尼克号》剧本练习与原图](docs/titanic-story-to-frame.md)　[原创故事《最后一张照片》](docs/last-photo-art-development.md)　[《末班证词》反打](docs/last-bus-testimony-asset-pack.md)

<a id="motion"></a>

## 七部短片，哪些镜头值得留？

**《目送》这版，我们放弃了。** 开场误把三格分镜一起放了出来。即使剪掉这一秒，后排的眼睛依然比前排先睁开。等最近的眼睛终于转动，列车已经出了画。

[看《目送》失败复盘](zy-cinematic-realism/references/motion-cases.md#farewell)　[再看《共呼吸》，谁接住了乘客的哈欠？](zy-cinematic-realism/references/motion-cases.md#breath)

| 再看一遍 | 留意这一刻 |
| --- | --- |
| [白鸽](zy-cinematic-realism/references/motion-cases.md#dove) | 白翼扫过镜头，先露出哪一缕头发？ |
| [台球](zy-cinematic-realism/references/motion-cases.md#billiards) | 球桌回到原位，连播三次还有停顿吗？ |
| [第七号夜曲](zy-cinematic-realism/references/motion-cases.md#nocturne) | 薇拉的鞋底踩实窗框，墙面才转成跑道。 |
| [查无此人](zy-cinematic-realism/references/motion-cases.md#missing) | 影子沿着裤脚爬上去，自己却多了一道影子。 |
| [流星的由来](zy-cinematic-realism/references/motion-cases.md#meteor) | 观众记住了星星的弯尖，能说出小铁匠为什么倒出整桶星星吗？ |

[七案手记](zy-cinematic-realism/references/motion-cases.md) 记录了 13 条历史样片的取舍。这里提供文字复盘，改写的镜头还未重新生成。

**[《第七号夜曲》15 秒首帧与运镜提示词](docs/examples/v3-motion/README.md)**　[45 秒追逐拆解](docs/v3-motion.md)

<a id="core-workflows"></a>
<a id="use-cases"></a>
<a id="advanced"></a>

<a id="asset-pack"></a>
<a id="continuity"></a>
<a id="prompt-doctor"></a>

## 按手上的材料找工具

| 手上有 | 可以直接这样说 | 深入了解 |
| --- | --- | --- |
| 一段剧本 | 先找出两人关系转变的一刻，只做场景美术概念。 | [剧本开发](zy-cinematic-realism/references/story-visual-development.md) |
| 两张参考 | 第一张只管颜色，第二张只管构图。 | [解梦](zy-cinematic-realism/references/dream-decode.md) |
| 一张首帧 | 只有首尾帧入口，中间的追视写进动作。 | [选帧](zy-cinematic-realism/references/first-frame.md) · [分镜](zy-cinematic-realism/references/motion-director.md) |
| 一组定稿 | 下一镜要反打，只补缺少的参考。 | [资产](zy-cinematic-realism/references/asset-pack.md) · [连续性](zy-cinematic-realism/references/continuity-cards.md) |
| 两条样片 | 对齐出杆那一刻，判断哪条值得上高清。 | [审片](zy-cinematic-realism/references/motion-review.md) |
| 一处问题 | 构图和脸都保留，只修过亮的背景。 | [局部修复](zy-cinematic-realism/references/result-repair.md) |

<a id="historical-director-comparison"></a>
<a id="director-method"></a>
<a id="creative-grammar"></a>

<details>
<summary><strong>换个机位再看一次 · 证据室的六种拍法</strong></summary>

<p><a href="docs/images/director-style-comparison/baseline.webp"><img width="49%" src="docs/images/director-style-comparison/baseline.webp" alt="基准构图，侦探举着员工卡比对墙上投影"></a> <a href="docs/images/director-style-comparison/wong-kar-wai.webp"><img width="49%" src="docs/images/director-style-comparison/wong-kar-wai.webp" alt="王家卫方法参考，门框和玻璃遮住侦探的一部分"></a></p>

左边先看清侦探在比对什么，右边隔着玻璃看他，更像有人在门外目睹这一刻。[六种视角与完整提示词](docs/director-style-comparison.md) 来自 v1.2 的同场景对照。

当前工作流可指定轻微、明确或强烈的参考程度，优先保留你锁定的动作和机位。[38 位导演索引](zy-cinematic-realism/references/directors/index.md) · [参考强度](zy-cinematic-realism/references/director-routing.md)

</details>

<a id="model-router"></a>

**图像**　Midjourney V9、GPT Image 2.5、Seedream 5.5、Nano Banana。可按需指定 GPT Image 2、Seedream 5.0 Pro 或 Midjourney V8.2 编辑流程。

**视频**　[可灵 4.5 Preview](zy-cinematic-realism/references/models/kling-45.md) 和通用分镜。造梦师交付方案和提示词，生成在你选择的工具中进行。可用时长、画幅和输入位置以实际界面为准。

<details>
<summary><strong>摄影、画风迁移和连续创作资料库</strong></summary>

- **摄影设定**　[口语上手](docs/v2.7-quick-start.md) · [摄影指南](docs/capture-design.md) · [53 项摄影语言](zy-cinematic-realism/references/camera-language-dictionary.md) · [器材库](zy-cinematic-realism/references/equipment-library.md) · [电影镜头](zy-cinematic-realism/references/cinema-shot-library.md)
- **创作案例**　[雪地西部片选型](docs/v2.7-camera-arsenal-snow-western.md) · [天文台的普通提示词和 Jury JSON](docs/v2.7-style-output-case.md) · [操作演示](docs/v2.7-video-tutorial.md) · [深夜公寓](docs/images/scene-private-aftermath.webp) · [历史作品](docs/visual-guide.md)
- **换模型或继续项目**　[模型选择](zy-cinematic-realism/references/model-routing.md) · [提示词编译](zy-cinematic-realism/references/prompt-compiler.md) · [跨对话交接](zy-cinematic-realism/references/project-handoff.md)

</details>

<a id="install-codex"></a>
<a id="use-chatgpt"></a>
<a id="install"></a>

## 安装与升级

**[下载 v3.0.0 完整安装包](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)**　·　[SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256)　·　[版本说明](RELEASE_NOTES.md)

- **ChatGPT**　有 Skills 入口时[上传完整 ZIP](docs/getting-started.md#use-chatgpt)。没有入口时，粘贴[基础聊天版](docs/chat-starter-zh.md)即可试用。
- **Codex**　按[安装教程](docs/getting-started.md#install-codex)导入仓库中的 [zy-cinematic-realism 文件夹](https://github.com/popopo-99/zy-cinematic-realism/tree/main/zy-cinematic-realism)。

旧版和测试版共用 `$zy-cinematic-realism`。先备份旧目录，再整体替换，重新加载后检查版本号。只复制入口文件会遗漏案例和参考库。

<a id="repository-structure"></a>
<a id="validation"></a>

<details>
<summary>验证范围与版本历史</summary>

自动检查覆盖版本、资源引用、安装包内容和校验值。作品来自各自标注的创作阶段。人工回归题用于复测，画质与叙事需要查看实际输出。

[3.0](RELEASE_NOTES.md#validation-scope) · [2.7](RELEASE_NOTES.md#validation-v27) · [2.6](docs/validation-v2.6.md) · [2.5](docs/validation-v2.5.md) · [2.4](docs/validation-v2.4.md) · [回归题](zy-cinematic-realism/tests/manual-regression.md) · [全部更新](CHANGELOG.md)

</details>

<a id="community"></a>
<a id="license"></a>

---

**造梦师 · ZY / popopo-99**　感谢 [Jury](docs/capture-design-credits.md) 对摄影设定和器材研究的贡献，也感谢[参与创作与测试的朋友](docs/community.md)。

项目采用 [CC BY-NC 4.0](LICENSE)。改编分享请保留署名与来源，商业使用或重新打包售卖需另获授权。生成的提示词与作品不自动归项目作者所有。

[授权与联系](docs/licensing.md)　·　[NOTICE](NOTICE.md)　·　[反馈问题](https://github.com/popopo-99/zy-cinematic-realism/issues)　·　[返回顶部 ↑](#top)
