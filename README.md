<a id="top"></a>

<h1 align="center"><a href="docs/dream-decode-example.md"><img src="docs/brand/dream-director-zh.webp" width="100%" alt="造梦师 3.0 · Dream Director。雨夜末班车上，两位侦探隔着空座沉默。点击查看画风拆解。"></a></h1>

<p align="center"><strong>造梦师 3.0 · 给 ChatGPT 和 Codex 的视觉创作 Skill</strong><br>从一张参考图或一段剧本出发，写图像提示词、设计镜头，再对照成片找出值得改的那一拍。</p>

<p align="center">
  <a href="https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip"><img src="docs/brand/get-zh.svg" width="108" alt="下载造梦师 v3.0.0 正式版 ZIP"></a>&nbsp;
  <a href="docs/getting-started.md"><img src="docs/brand/guide-zh.svg" width="96" alt="安装指南"></a>
</p>

<p align="center"><a href="#quick-start">上手</a> · <a href="#motion">七案</a> · <a href="#showcase">图库</a> · <a href="#advanced">资料库</a> · <a href="README_EN.md">English</a></p>

<a id="input-card"></a>
<a id="quick-start"></a>

## 01　从封面这班车开始

两个侦探审讯失败，坐末班车回去。谁都不肯先开口。**只动一道窗外的光，能不能让他们对视一次？**

安装后附上[无字原图](docs/images/hero-night-bus.png)，复制下面这段。想先试试，也可以用[免安装聊天版](docs/chat-starter-zh.md)。

```text
请用 $zy-cinematic-realism，把这张夜班公交图当作唯一首帧。
8 秒，一镜到底，机位留在后排。两个人都不回头。
右侧车窗映出两张脸，视线在玻璃里短暂相遇。
车驶过路灯，倒影淡去。
保留大面积暗部、玻璃雨痕和冷绿顶灯。只给可灵 4.5 提示词。
```

这是用封面设计的练习。生成后先静音看一遍。能否在灯光退去前分清两道视线？如果看不清，先只延长反光停留的时间。

<a id="dream-decode"></a>

<details>
<summary><strong>想先做一张静帧？试试把公交车的光带进修表铺</strong></summary>

```text
请用 $zy-cinematic-realism，只借用参考图里的冷暖关系、暗部和玻璃反射。
凌晨，修表师在工作台前合上怀表，胸像中景。
保留手和表盖上的一点暖光。不要带入公交、侦探或原来的服装。
给我 Midjourney V9 提示词。
```

[无字参考图](docs/images/hero-night-bus.webp) · [五条视觉规律与画风迁移示例](docs/dream-decode-example.md) · [解梦卡](zy-cinematic-realism/references/decode-card.md)

</details>

<a id="motion"></a>

## 02　让窗格变成跑道

[![《第七号夜曲》运镜示意，约 5 秒两侧亮窗竖直，6 秒横置，7 秒再次竖起。](docs/brand/nocturne-roll.webp)](docs/v3-motion.md)

<sub>《第七号夜曲》　／　00:05 — 00:07　／　按窗格朝向绘制的示意图，非影片截帧。</sub>

翻转镜头时，先给观众一件可以盯住的东西。跟着那根金色窗框，直到薇拉的鞋底踩实。同一面墙，就成了她脚下的跑道。

**[15 秒一镜到底，含首帧和视频提示词](docs/examples/v3-motion/README.md)**　·　[45 秒追逐拆解](docs/v3-motion.md)

### 七部短片，七个具体问题

| 镜头笔记 | 看片时先看什么 |
| --- | --- |
| [白鸽](zy-cinematic-realism/references/motion-cases.md#dove) | 白翼遮住镜头，观众下一眼能找到谁？ |
| [台球](zy-cinematic-realism/references/motion-cases.md#billiards) | 回到同一张球桌，连播时还会顿一下吗？ |
| [第七号夜曲](zy-cinematic-realism/references/motion-cases.md#nocturne) | 机位翻转、人变成豹，如何跟住同一条追逐路线？ |
| [查无此人](zy-cinematic-realism/references/motion-cases.md#missing) | 黑影从地砖爬上裤脚，怎么避免它自己又长出一道影子？ |
| [流星的由来](zy-cinematic-realism/references/motion-cases.md#meteor) | 认出了弯尖星，观众也看懂了小铁匠为什么倒出整桶星吗？ |
| [目送](zy-cinematic-realism/references/motion-cases.md#farewell) · **反例** | 三格分镜出现在片头。剪掉第一秒，追视顺序为什么还是错的？ |
| [共呼吸](zy-cinematic-realism/references/motion-cases.md#breath) | 一次哈欠传到机械巨脸，静音看手机还能读到远处的回应吗？ |

[完整七案](zy-cinematic-realism/references/motion-cases.md) 收录 13 条历史样片的文字观察、提示词改写与选片理由。改写片段尚未重新生成。

<a id="showcase"></a>
<a id="story-to-frame"></a>

## 03　看一场戏如何变成三张图

[![三等舱舞会的三张视觉开发图，依次是跟随舞步、主动拉手、桌边相笑。](docs/brand/dance.webp)](docs/titanic-story-to-frame.md)

**跟着跳 → 拉他走 → 一起笑。** 只看两个人的手，就能读到谁在带领舞步。这三张图来自 v2.5 的《泰坦尼克号》剧本练习。点击画面可查看单张大图和提示词。

[剧本与分镜](docs/titanic-story-to-frame.md)　·　[原创故事《最后一张照片》](docs/last-photo-art-development.md)　·　[《末班证词》从定稿到反打](docs/last-bus-testimony-asset-pack.md)

<a id="historical-director-comparison"></a>
<a id="director-method"></a>
<a id="creative-grammar"></a>

### 同一间证据室，站在哪里看？

<p><a href="docs/images/director-style-comparison/baseline.webp"><img width="49%" src="docs/images/director-style-comparison/baseline.webp" alt="基准构图，侦探举着员工卡比对墙上投影"></a> <a href="docs/images/director-style-comparison/wong-kar-wai.webp"><img width="49%" src="docs/images/director-style-comparison/wong-kar-wai.webp" alt="王家卫方法参考，门框和玻璃遮住侦探的一部分"></a></p>

左边先看清侦探在比对什么，右边隔着玻璃看他，更像有人在门外目睹这一刻。[六种视角与完整提示词](docs/director-style-comparison.md) 来自 v1.2 的同场景对照。

<details>
<summary>再看四种视角 · 库布里克、维伦纽瓦、芬奇、马力克</summary>

<p><img width="49%" src="docs/images/director-style-comparison/stanley-kubrick.webp" alt="库布里克参考，正面展开的证据墙"> <img width="49%" src="docs/images/director-style-comparison/denis-villeneuve.webp" alt="维伦纽瓦参考，远处的亮墙和大片暗室"><br><img width="49%" src="docs/images/director-style-comparison/david-fincher.webp" alt="芬奇参考，背影与投影"> <img width="49%" src="docs/images/director-style-comparison/terrence-malick.webp" alt="马力克参考，低机位靠近手和卡片"></p>

按阅读顺序排列。当前工作流可指定轻微、明确或强烈的参考程度，优先保留你锁定的动作和机位。[38 位导演索引](zy-cinematic-realism/references/directors/index.md) · [参考强度](zy-cinematic-realism/references/director-routing.md)

</details>

<a id="model-comparison"></a>

### 同一匹黑马，四个模型怎么画？

<p><a href="docs/images/v2/model-compiler-gpt-image-2.webp"><img width="25%" src="docs/images/v2/model-compiler-gpt-image-2.webp" alt="GPT Image 2，银甲人物在黑马旁后仰"></a><a href="docs/images/v2/model-compiler-midjourney.webp"><img width="25%" src="docs/images/v2/model-compiler-midjourney.webp" alt="Midjourney，银甲人物站在黑马身侧"></a><a href="docs/images/v2/model-compiler-seedream-5-pro.webp"><img width="25%" src="docs/images/v2/model-compiler-seedream-5-pro.webp" alt="Seedream 5.0 Pro，海浪与银甲人物"></a><a href="docs/images/v2/model-compiler-nano-banana.webp"><img width="25%" src="docs/images/v2/model-compiler-nano-banana.webp" alt="Nano Banana，海岸上的黑马和银甲人物"></a></p>

从左到右为 **GPT Image 2、Midjourney、Seedream 5.0 Pro、Nano Banana**。海岸、黑马、银甲保持一致，人物的姿态和浪花的分量各不相同。[查看 v2.0 原始条件](docs/model-comparison.md)。这组样张仅供比较构图。

<a id="core-workflows"></a>
<a id="use-cases"></a>
<a id="advanced"></a>

<a id="asset-pack"></a>
<a id="continuity"></a>
<a id="prompt-doctor"></a>

## 04　按手上的材料找工具

| 手上有 | 可以直接这样说 | 深入了解 |
| --- | --- | --- |
| 一段剧本 | 先找出两人关系转变的一刻，只做场景美术概念。 | [剧本开发](zy-cinematic-realism/references/story-visual-development.md) |
| 两张参考 | 第一张只管颜色，第二张只管构图。 | [解梦](zy-cinematic-realism/references/dream-decode.md) |
| 一张首帧 | 只有首尾帧入口，中间的追视写进动作。 | [选帧](zy-cinematic-realism/references/first-frame.md) · [分镜](zy-cinematic-realism/references/motion-director.md) |
| 一组定稿 | 下一镜要反打，只补缺少的参考。 | [资产](zy-cinematic-realism/references/asset-pack.md) · [连续性](zy-cinematic-realism/references/continuity-cards.md) |
| 两条样片 | 对齐出杆那一刻，判断哪条值得上高清。 | [审片](zy-cinematic-realism/references/motion-review.md) |
| 一处问题 | 构图和脸都保留，只修过亮的背景。 | [局部修复](zy-cinematic-realism/references/result-repair.md) |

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

## 05　安装与升级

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
