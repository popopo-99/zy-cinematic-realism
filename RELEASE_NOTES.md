# 造梦师 v3.0.0 · 从画风到动作

[下载完整安装包](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip) · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256) · [安装与回退](https://github.com/popopo-99/zy-cinematic-realism/blob/v3.0.0/docs/getting-started.md) · [七案镜头笔记](https://github.com/popopo-99/zy-cinematic-realism/blob/v3.0.0/zy-cinematic-realism/references/motion-cases.md)

- **创作**　从画面里挑一个能驱动动作的细节。先选能独立开场的图，再写角色反应、镜头和落幅。支持 Midjourney V9 原画提示词与可灵 4.5 Preview 分镜提示词，具体控件以用户入口为准。
- **审片**　按同一个动作比较不同版本，分别判断道具身份、动机、接缝和高清重生风险。保留原有的图像创作、摄影设定、解梦与资产工作流。
- **七个原创案例**　《白鸽》《台球》《第七号夜曲》《查无此人》《流星的由来》《目送》《共呼吸》随安装包提供。每案附片段观察、提示词改写和选片建议。《目送》保留失败结论。
- **升级**　备份旧版后整体替换，调用名仍为 `$zy-cinematic-realism`。重载后可直接试 [15 秒一镜到底](https://github.com/popopo-99/zy-cinematic-realism/blob/v3.0.0/docs/examples/v3-motion/README.md) 或 [45 秒追逐拆解](https://github.com/popopo-99/zy-cinematic-realism/blob/v3.0.0/docs/v3-motion.md)。

<a id="validation-scope"></a>

## 验证范围

自动检查覆盖版本、资源引用、回归规则、干净解压、归档内容与校验值。七案基于 13 条历史样片，公开版仅提供文字复盘。重写片段未用正式版重拍。[28 道手动对照题](https://github.com/popopo-99/zy-cinematic-realism/blob/v3.0.0/zy-cinematic-realism/tests/manual-regression.md) 供独立验收，画质和叙事仍需看片判断。

<a id="release-notes-en"></a>

## Dream Director v3.0.0 · Art Direction in Motion

Design a shot around a visual detail, choose a usable opening frame and compare takes by event. The package includes seven written case studies in Chinese, including a failed storyboard opening. They draw on earlier footage. Automated checks cover packaging and workflow contracts. Rewritten examples await new renders.

[Installation guide](https://github.com/popopo-99/zy-cinematic-realism/blob/v3.0.0/docs/getting-started_EN.md) · Back up and replace the complete folder. Keep using `$zy-cinematic-realism`.

---

# Dream Director v2.7.0 — Capture Design & Dream Decode

造梦师 v2.7.0 · 摄影设定与解梦

[安装 ZIP](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v2.7.0/zy-cinematic-realism-v2.7.0.zip) · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v2.7.0/zy-cinematic-realism-v2.7.0.zip.sha256) · [中文安装指南](docs/getting-started.md) · [English installation guide](docs/getting-started_EN.md)

## 本次升级

1. **摄影武器库与口语引导**。用“眼睛清楚，后面的树也能认出来”说明目标，或直接指定机身、镜头、焦距与光圈。[53 项摄影语言](zy-cinematic-realism/references/camera-language-dictionary.md)、[器材与专业镜头](zy-cinematic-realism/references/equipment-library.md)及[电影摄影案例](zy-cinematic-realism/references/cinema-shot-library.md)按需查用。摄影选择与画面共用同一 Scene Master。[雪地西部片选型实录](docs/v2.7-camera-arsenal-snow-western.md)
2. **Dream Decode 画风反推与媒介适配**。为参考图指定身份、构图或画风等职责，提取造型、明暗、材质和色彩的视觉机制。通过 Style Capsule 复用获准迁移的规则，并按动画、CG 或插画的目标媒介编译。[Dream Decode](zy-cinematic-realism/references/dream-decode.md)
3. **统一交互与按需专业输出**。从一句自然语言开始，默认给可复制的普通提示词。按需先看 Capture Plan，或直接请求完整 Jury JSON Brief 和 HEX 设计色板。[一句话上手](docs/v2.7-quick-start.md) · [天文台文字案例](docs/v2.7-style-output-case.md)

## 安装、升级与第一条提示词

在 Codex 中安装完整 `zy-cinematic-realism/` 文件夹，或在支持 Skills 的 ChatGPT 工作区上传完整 ZIP。升级时先备份旧目录，再替换完整文件夹，避免同名副本。正式调用名沿用 `$zy-cinematic-realism`。

```text
请使用 $zy-cinematic-realism。白天树林里的人像，眼睛清楚，背景也能认出树，21:9。器材你决定，直接给我 Seedream 5.5 普通提示词。
```

把收到的提示词复制到所选生图入口。故事到画面、导演方法、视觉资产和连续性入口继续可用。新对话只写 Seedream 或即梦时采用 5.5，已约定的版本及明确指定的 5.0 Pro 继续沿用。

<a id="validation-v27"></a>
## 验证与成像证据

- **器材事实**以原厂资料及影片制作来源为准，分别标明产品规格、影片或段落的已知范围。
- **创作建议**包含取景、机位、焦距、光线和清晰范围的组合选择。雪地西部片是一次真实的文本选型调用。
- **生成模型表现**依据对应回图评价。天文台两组各一张，公开案例提供原始提示词和观察文字。当前证据不足以确认 JSON 或 HEX 的画质优势，也不足以证明生成结果精确模拟实际硬件。

## 来源与贡献

感谢 Jury 为造梦师摄影设定提供的迭代方案、器材研究、结构化摄影字段和实践反馈。项目由 ZY / popopo-99 创建并维护。[完整致谢和资料来源](docs/capture-design-credits.md) · [CC BY-NC 4.0 与授权范围](docs/licensing.md)

<a id="release-notes-v27-en"></a>
## Release notes in English

1. **Camera & Lens Arsenal and conversational capture guidance.** Describe how the shot should look, or specify equipment and parameters directly. Look up [53 camera-language terms](zy-cinematic-realism/references/camera-language-dictionary.md), [cameras and cinema lenses](zy-cinematic-realism/references/equipment-library.md), and [sourced film examples](zy-cinematic-realism/references/cinema-shot-library.md) as needed. [Snowy Western equipment walkthrough in Chinese](docs/v2.7-camera-arsenal-snow-western.md)
2. **Dream Decode and media adaptation.** Assign roles to references, extract how they handle form, values, materials and color, and save approved rules in a Style Capsule for reuse across scenes or media. [Dream Decode workflow](zy-cinematic-realism/references/dream-decode.md)
3. **One conversational entry with optional professional output.** Get a plain-text prompt from an everyday request. Ask for a Capture Plan when you want to review the setup, or request a complete Jury JSON Brief with a HEX design palette directly. [Observatory case inputs and observations in Chinese](docs/v2.7-style-output-case.md)

**Install and upgrade.** Download the ZIP above and install the entire `zy-cinematic-realism/` folder in Codex, or upload the full ZIP to a ChatGPT workspace with Skills. Back up and replace the previous folder to avoid duplicate installs. Keep using `$zy-cinematic-realism`. Try “Use $zy-cinematic-realism. Daylight forest portrait, sharp eyes, recognizable background trees, 21:9. Give me a plain-text Seedream 5.5 prompt.” Paste the prompt into your generation interface. Story, director, asset and continuity workflows remain available. Explicit Seedream 5.0 Pro and previously established versions are supported. [Installation guide](docs/getting-started_EN.md)

**Evidence.** Manufacturer specifications and sourced production records describe equipment. Capture settings are creative choices. The snowy Western walkthrough records a real text call. The observatory case reports an exploratory run with one output per group, which cannot establish a quality advantage for JSON or HEX or exact hardware simulation. Its images are held locally.

Thanks to Jury for the workflow contributions, equipment research, structured photography references, and practical feedback. Dream Director is created and maintained by ZY / popopo-99 under CC BY-NC 4.0. [Credits and sources](docs/capture-design-credits.md) · [Licensing scope](docs/licensing.md)

---

# 造梦师 v2.6.0 — 从画面到资产

**DREAM DIRECTOR v2.6.0 — Frame to Assets**

**正式版：v2.6.0 · 2026-11-03（Asia/Shanghai）。** [下载完整安装包](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v2.6.0/zy-cinematic-realism-v2.6.0.zip) · [SHA-256 校验文件](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v2.6.0/zy-cinematic-realism-v2.6.0.zip.sha256) · [版本页面](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.6.0)

当一张画面已经有了方向，后续反打、背面、手部或新场景需要可复用的参考。本版增加按镜头需要准备资产的流程，接入原有场景母版、连续性、解梦、模型编译与修复。

## 新增：视觉资产包 / Asset Pack

### 1. 根据下一镜准备素材

从后续动作和机位判断缺什么：人物身份、服装背面、道具结构、必要空间视角或空景。已有参考足够时直接复用，不强制完整三视图、固定图片数量或每次都做全套资产。

例如，只接窗边反打和录音带近景，可以沿用已有的人物与证物参考；只有后续出现背面下车时，才补充未展示的背部服装与裤鞋设计。

### 2. 让每张参考只控制自己的部分

人物页控制身份和相关服装，道具页控制物件结构；正式镜头的构图、媒介、影调和光源继续按用户选定的视觉方向处理。中性灰底、工作光、站姿与展示锐度不会因为出现在参考页中就获得成片风格的控制权。

纸本插画等非摄影媒介继续保留自己的制作逻辑。纽约、复古暗调、遮挡构图和宽画幅均是本次案例选择，不是资产包的通用默认。

### 3. 区分看见的细节与新设计

原图没有展示的鞋、衣服背面、被人物挡住的座面或新增街景，保留为待定或候选设计；暗处看不清的纹理不冒充确定事实。认可影调、人物或服装时，记录对应范围，方便后续沿用。

### 4. 增加道具状态检查与局部修复

接后续镜头时，关注持有人、握持的手、手部占用、开合状态、数量和标记位置。实际回图出现问题后，再按证据修复相关区域；普通换机位造成的外观变化不直接判成错误。

### 5. 按请求交付方案、Prompt 或图片

只要方案就交方案，只要 Prompt 就交 Prompt。明确要求完整视觉试作时，可继续完成必要素材、后续镜头、检查与局部修复；素材清单与图片生成保持区分。批量修订时只追踪受影响的素材和镜头，不因改影调就重做全部人物结构参考。

## 新案例：《末班证词》

1987 年纽约，两名侦探坐夜班公交返回警局，录音带盒上的异常让他们怀疑证物被动过手脚。

[完整图像案例](docs/last-bus-testimony-asset-pack.md)展示了用户反馈后的影调纠正、人物与证物参考复用、空车厢、老侦探近景、搭档反打、黎明街头，以及一次盒盖状态局部修复。[实际 Prompt 与参考职责](docs/last-bus-testimony-prompts.json)同时保留。用户确认本组结果可继续使用；作者提供的六张原始风格参考未复制到公开图库。

## 使用示例

```text
请使用 $zy-cinematic-realism：
这张的影调可以继续，后面要背面下车和证物近景。
准备必要资产的方案与 Prompt，先不要生图。
已有参考能用就复用，未展示的背部和鞋标为候选设计。
```

## 文档、验证与兼容

- 中英文首页、安装教程与自包含聊天入门版新增资产包说明；[工作流](zy-cinematic-realism/references/asset-pack.md)接入既有 Scene Master、连续性、Dream Decode、模型编译与修复。
- 导演库/本地链接、Skill 契约和打包检查通过 GitHub Actions；[验证记录](docs/validation-v2.6.md)区分静态校验、实际文字响应和图像检查。
- [两类独立文字试用与一次重跑](docs/behavior-check-v2.6.md)覆盖必要素材规划、低照细节不确定性、插画媒介与身份参考职责。AP01–AP08 是行为规范，未声称八例全部独立执行；本次图像案例为定性验证，未做普遍质量或效率增益的受控比较。
- 调用名 `$zy-cinematic-realism`、38 位导演、四模型适配、原署名和 CC BY-NC 4.0 许可证保持兼容。

## 安装与升级

下载附件 `zy-cinematic-realism-v2.6.0.zip` 与 `.zip.sha256`，或使用 [完整 Skill 源码](zy-cinematic-realism)。先备份旧目录，再用完整 `zy-cinematic-realism/` 文件夹替换；只复制入口文件会漏掉方法库，不要保留两个同名安装副本。

安装 ZIP 只有一层顶级目录，含 79 个文件、219,223 字节；不含公开案例图库和作者原始风格图。源码、隔离解包与本地安装已逐文件比对。

SHA256：`97252e95bfdb8b21df61aa9f764959c45301bccf4e975926b1d0d17a8f4fd11d`

## English

v2.6.0 adds **Asset Pack / Frame to Assets**. Start from an available frame and requested later shots, reuse sufficient references, and derive only the missing character, wardrobe, prop or location assets. Keep identity/object references separate from narrative medium, look, camera and light; preserve unseen details as proposals and track current prop/hand/open-close state. Deliver planning, prompts or generated images according to the request.

The actual **Last Bus Testimony** prototype includes look correction, reused references, later frames and a targeted lid-state repair. Chinese/English onboarding and chat starters are updated. Two independent text tasks and one rerun are recorded separately from eight manual specifications; the example does not establish general quality or efficiency gains. The invocation name, 38-director library, four adapters, attribution and license remain compatible. Install the complete versioned ZIP and replace the full old folder after backup.

---

## Previous release — v2.5.0

# 造梦师 v2.5.0 — 剧本到画面

**DREAM DIRECTOR v2.5.0 — Story to Frame**

**正式版：v2.5.0 · 2026-10-04。** 下载与版本说明见 [GitHub Release](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.5.0)；实际构建、图片与检查结果见[验证记录](docs/validation-v2.5.md)。

v2.5 从一段可读故事或剧本开始，先理解人物的目标、阻力和变化，再按当前用途开发给导演讨论的场景美术概念，或挑关系变化的叙事关键画面。设计方案最后接入已有 Scene Master、连续性设定与模型编译。

- **自然语言入口：**“先做给导演讨论的场景美术概念。”或“挑人物关系变化的关键画面。”按当前请求推进，不强制二选一菜单、额外多图或模型问卷。
- **事实与设计分开：**原文明示、剧情解读和新导演建议分别呈现；可读取的片段是分析依据，电影记忆与剧照不作为剧本证据。
- **美术概念与叙事画面各有用途：**美术概念讨论空间、材料、人物造型、道具与光线的候选设计；关键画面呈现关系变化中的具体瞬间。只分析时就只交分析，方案需要再编译成目标模型 Prompt；Skill 不自动生图。
- **每帧一个瞬间：**保留原稿动作顺序与地点，选一个可见动作成为关键画面；只有分析需求时先交分析。
- **《泰坦尼克号》实战：**取 James Cameron 署名剧本第 85、87 场三等舱舞会，展示“剧情分析 → 视觉提案 → 参考解梦 → Image2 外部生成 → 检查”。用户认可 P01 作为后续视觉方向，随后在外部重做 P02/P03 并确认可以使用；案例展示这三张结果及真实检查记录。旧差评稿与本轮提供的文字分别保留，不伪装成受控版本比较。配图为原创视觉开发，非电影剧照；来源与新增设计见[案例页](docs/titanic-story-to-frame.md)。
- **《最后一张照片》定性试用：**[案例记录](docs/last-photo-art-development.md)保留最初美术提案与本轮三张外部回图：空椅邀请、靠肩小笑和无人空间美术。用户确认后续图可用于案例；器材造型与朝向仍作连续性讨论点。未做受控对比或宣称普遍画质提升。
- **同步上手文档：**中英文首页、安装教程与自包含聊天入门版增加剧本入口，基础聊天版仍明确自身范围。

静态检查、文本行为验证和用户图片反馈分别记录。两版文字输出及同一次压缩修订已保存；原计划六图比较未完成，后续参考驱动的外部修订不属于受控 A/B，不据此宣布新版胜出。新美术案例也不证明电影画质整体提升。查看[文字比较](docs/titanic-comparison-v2.5.md)、[本次验证记录](docs/validation-v2.5.md)与[CHANGELOG](CHANGELOG.md)。

**Install / Upgrade:** 下载 [v2.5.0 完整安装 ZIP](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v2.5.0/zy-cinematic-realism-v2.5.0.zip)（[SHA-256 校验文件](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v2.5.0/zy-cinematic-realism-v2.5.0.zip.sha256)），或从 [main 分支](https://github.com/popopo-99/zy-cinematic-realism/tree/main/zy-cinematic-realism)安装，完整替换旧目录。安装包保留单层 `zy-cinematic-realism/` 结构，调用为 `$zy-cinematic-realism`，许可证为 CC BY-NC 4.0。

**English:** Story to Frame reads character goals, resistance, and change, then develops scene art concepts for director discussion or narrative key frames for the requested purpose. Art concepts explore candidate spaces, materials, character looks, props, and light; key frames show one specific moment of relationship change. The workflow does not require a two-option menu, extra image set, or model questionnaire. Analysis-only requests stay analysis-only; plans still need model-native prompt compilation, and the Skill does not generate images automatically. Facts, interpretation, and new proposals remain distinct. The Titanic case displays the P01 direction and replacement P02/P03 images confirmed usable by the user, with the supplied prompts and actual observations. Earlier failed results remain recorded separately. The Last Photo trial now includes three follow-up images accepted for case display: the empty-chair invitation, shoulder lean with a small smile, and an empty-room art concept. Camera design and direction remain continuity discussion points; the trial has no controlled comparison or production lock. Actual text runs and an additional compression round are preserved. The planned image comparison was not completed; these cases do not establish an A/B winner or general image-quality improvement. v2.5.0 is the stable release; install the complete versioned ZIP or use the main-branch source.

---

## Previous release — v2.4.0

# 造梦师 v2.4.0 — 创作控制与继续使用

**DREAM DIRECTOR v2.4.0 — Creator Control & Continuity**

v2.4 围绕已有方法改善控制与入口：从一句话开始，明确哪些决定可以改，带着已接受的状态继续创作。

- **导演强度真实分流：**轻微选少量兼容特征，明确形成可辨识决定，强烈在未锁定维度中追求结构差异。不指定时默认明确；需要此前的强烈演绎请显式写“强烈 / iconic”。任何强度都不能覆盖用户固定的动作、机位、构图、光源与画幅。
- **四轴服务编译：**四轴仍是专业规划与检查结构，但不再强迫每条 Prompt 带相同标签。模型适配器和用户要求决定最终表达；只要 Prompt 就只给 Prompt。
- **可继续修改：**普通创作按需呈现少量关键画面决定；后续只改指定变量，并保留此前接受的修改。
- **跨对话交接：**按请求整理完整项目交接卡，记录已知状态、视觉规律、参考职责、累计修改、真实图像状态和下一步。新对话重新提供卡片与所需图片，不声称自动记忆。
- **第一次使用提前：**中英文 README 按上手、任务、案例、安装与进阶文档重排。长教程、历史作品、完整致谢和授权内容仍保留。
- **基础聊天版：**没有 Skills 入口时可用自包含入门文本；明确不包含完整导演库或参数适配器。只粘贴主 SKILL.md 不再被描述为完整安装。
- **作品与证据分开：**原作品保留历史标注，新增解梦文本示例标明尚未生成迁移图。PNG 的展示副本采用无损 WebP，原图保留；不宣称页面速度或生图质量已经提升。

这些是实现的行为与文档变化，不是已经证明的新旧版图像质量排名。查看 [验证记录](docs/validation-v2.4.md)、[CHANGELOG](CHANGELOG.md) 与 [手动图像对照协议](zy-cinematic-realism/tests/manual-regression.md)。

**Upgrade:** 下载 `zy-cinematic-realism-v2.4.0.zip`，完整替换旧目录。安装包只有一层顶级 `zy-cinematic-realism/`，包含 Skill、references、assets、tests、LICENSE 与 NOTICE；图库和仓库文档不进入包内。调用仍是 `$zy-cinematic-realism`，许可证仍是 CC BY-NC 4.0。

**English:** Director requests now honor subtle / clear / strong strength, with clear as the unspecified default and locked dimensions excluded from differentiation. Four axes remain internal planning rather than mandatory native-prompt labels. Opt-in handoff preserves cumulative state without invented persistence. Bilingual first-use docs and self-contained basic chat editions are included. Historical images and ungenerated text examples are labeled honestly. Static checks and independent text checks do not establish image-quality or human usability gains.

---

## Previous release — v2.3.0

# 造梦师 v2.3.0 — 解梦

**DREAM DIRECTOR v2.3.0 — Dream Decode**

> 不是复制参考图，而是判断什么值得被带走。

Dream Decode 不只描述参考图里有什么，还识别可迁移的视觉规律，并用新的 Scene Master 编译新画面。

- **Decode the visual logic：**区分来源内容与媒介、色彩、空间、材质和观看关系，提炼完整 5–8 条核心梦律，最终 Prompt 只激活相关的 3–5 条。
- **Preserve new scene intent：**用户明确指定的构图、景别等 `USER-LOCKED` 决策优先；参考图只合理填充或适配 `OPEN` 选择。
- **Reference Medium First：**纸本插画、风格化 3D 或游戏截图不会被默认改成摄影或现代写实渲染；摄影参考继续使用摄影逻辑。
- **Multi-reference roles：**每张图按指定职责贡献颜色、构图、人物或材质；冲突媒介不自动平均，明确要求融合时指定主媒介与次级构造规则。
- **Decode Card reuse：**将主要媒介、完整核心梦律、迁移范围、来源残留、失效警报以及有证据时的表达机制保存为可再次提供的卡片；卡片不是最终 Prompt 或自动数据库。
- **More precise repair：**先分清有效适配与真实漂移，再对媒介、表达机制或其他失效变量做局部修复。
- **Independent Model Compilers：**同一 Scene Master 可分别编译为 GPT Image、Midjourney、Seedream 和 Nano Banana 的原生 Prompt。

技术名称仍为 `zy-cinematic-realism`，显式调用仍为 `$zy-cinematic-realism`。原有 Create、Transcode、Continuity、Director、Style、Prompt Doctor 等工作流保持兼容；v2.3 是 v2.2 Dream Decode 基础的正式进化。许可证仍为 CC BY-NC 4.0。

安装包 `zy-cinematic-realism-v2.3.0.zip` 只包含一个顶级 `zy-cinematic-realism/` Skill 文件夹。解压后完整替换旧版目录，避免同时安装多个同名副本。

---

## v2.2.0 — 解梦基础（开发历史）

## Dream Decode

**造梦师会造梦了，现在也会解梦了。**

以前，造梦师主要从你的文字意图出发，建立 Scene Master，再编译成不同模型能够执行的 Prompt。

v2.2 新增「解梦」。

现在你可以提供一张或多张参考图片，让造梦师分析它们的构图、光线、色彩、材质、空间、镜头、人物关系与图像媒介特征，并进一步判断哪些是真正可以迁移的视觉规律，哪些只是参考图里的具体内容。

它不只是 Image-to-Prompt。

它试图回答：

> 这张图为什么会长成这样？

核心原则：

`TRANSFER VISUAL LOGIC. PRESERVE NEW SCENE INTENT.`

## 三层解梦

- **Scene Facts**：人物、服装、地点、建筑、道具、品牌、文字和事件等参考图的具体事实。仅参考画风时，这些内容不会进入新场景。
- **Visual Grammar**：色彩关系、光线与曝光行为、材质、纹理、媒介、渲染或捕捉特征、细节密度和反俗套规则等可迁移视觉语言。
- **Hybrid Decisions**：构图、机位、人物占比、焦点、遮挡、负空间、空间层次、调度与光线方向等同时服务场景和风格的决策。它们必须结合新 Scene Intent 决定保留、适配或放弃。

完整分析会进一步压缩成 5–8 条可执行的 **Core Visual Rules / 核心梦律**，并通过显式 **Transfer Scope / 迁移范围** 决定哪些规律强继承、哪些按新场景调整、哪些不得迁移。Prompt Compiler 优先使用核心梦律、迁移范围、相关视觉语法和 Scene Master，不会把完整解梦卡全量塞进最终 Prompt。

## Reference Role Router

每张参考图会先获得明确职责。用户指定永远优先，例如：

```text
图一：颜色与曝光
图二：构图与机位
图三：人物身份
图四：材质与纹理
```

Skill 不会把所有图片自动当成 Style Reference，也不会因为上传了图片就覆盖用户明确写出的 Scene Master Facts。

## 单图、多图与迁移

- **Single Decode**：分析一张图为什么呈现当前效果，而不是只列风格标签。
- **Consensus Decode**：从多张 moodboard 中寻找稳定共同规律，同时保留焦段等 Variable Traits。
- **Role-Based Decode**：按每张图的职责分别提取和组合，不做错误交集。
- **Decode Transfer**：用新的 Scene Master 加 Decoded Visual Grammar 重新编译，不在旧 Prompt 上机械替换名词。

同一份 `Scene Master + Decoded Visual Grammar` 仍会分别通过 GPT Image 2.5、Midjourney V8.2、Seedream 5.0 Pro 与 Nano Banana Adapter 独立编译。

## 解梦卡与解梦校正

**Decode Card / 解梦卡**把一次成功解梦命名化、结构化为可再次提供给 Skill 的视觉语法档案。正式 schema 包括一句话视觉定义、5–8 条 Core Visual Rules / 核心梦律、按需展开的 Visual Grammar、显式 Transfer Scope、Allowed Variation、Source Residue 与 Drift Warnings；系列或 Remix 才按需加入单轴复用原则。它不是最终生成 Prompt、永久数据库或对原图全部属性的复制。

当原始参考图与生成结果之间出现差异时，**Decode Repair / 解梦校正**会先区分 `Valid Adaptation` 与 `Actual Drift`。为服从新 Scene Intent 而调整人物占比、构图或机位属于有效适配；只有无正当原因破坏核心梦律、强继承规则或带回默认不继承内容的差异，才会作为最多三个主导漂移接入现有 Prompt Doctor：

```text
Dominant Drift
→ CHANGE ONLY
→ PRESERVE EXACTLY
→ target-native repair prompt
```

构图正确而光线和材质漂移时，只修光线与材质，不重做人物、动作、空间与机位。

## 与 v2 架构的关系

v2.2 没有推倒 v2 架构：

- Scene Master 继续是场景事实的唯一事实源。
- Decoded Visual Grammar 是并列的风格层，不混入场景事实。
- Model Compiler 继续按目标模型独立编译。
- Result Repair 继续执行最小范围修复。
- Continuity Bible 继续负责人物、服装、道具、地点、地理、故事状态与稳定光源；Decode Card 只提供系列共享视觉语言。
- Director、Style Card、Cinematography、Transcode、Prompt Check、One Variable Remix 与 Creative Shuffle 全部保持兼容。

## Regression Coverage

Dream Decode 手动回归扩展至 18 个案例，在原有 style-only、混合构图、多图路由、Decode Repair 与场景污染基础上，补充禁用术语、核心梦律压缩、显式迁移范围、有效适配、来源残留和按核心规则编译检查。

## Upgrade

从 v2.1.x 试用 v2.2 开发快照时，用新的 `zy-cinematic-realism/` 文件夹完整替换旧目录，避免同时安装多个同名副本。调用名仍为 `$zy-cinematic-realism`。v2.2.0 未创建或发布 ZIP、Git tag 或 GitHub Release。

## License

继续采用 CC BY-NC 4.0；技术 skill name、作者、许可证与仓库来源保持不变。

---

## Previous release — v2.1.1

# 造梦师 v2.1.1

## GPT Image 2.5 Compatibility Update

**OpenAI Adapter 更新到 ChatGPT Images 2.5 能力基线。原有 Scene Master 不需要因为模型升级而推倒重来。**

这是 v2.1 系列的兼容性补丁。Scene Master、Creative Grammar、Model Compiler、Prompt Doctor、Continuity Bible 与 Transcode 架构保持不变。

`MODEL SYNTAX MAY CHANGE. SCENE LOGIC MAY NOT.`

## 官方能力与迁移

[OpenAI 2.5 发布说明](https://openai.com/index/introducing-chatgpt-images-2-5/)更新了细节保真、自然光线与纹理、参考主体保留、编辑精度、多轮一致性和速度；生成延迟相对 Images 2.0 **最多降低 50%（up to 50%）**，不是画质提升 50%。官方资料核对日期：2026-09-09。

按照 [官方迁移指南](https://developers.openai.com/api/docs/guides/image-prompting)，已验证有效的 GPT Image 2 Prompt 优先原样测试 2.5，首轮尽量保持 Prompt、参考图、场景事实、画幅与限制一致。只在发现具体失败变量后局部修复。

## 本次更新

- 普通 GPT Image / ChatGPT 生图请求默认使用 2.5-compatible Adapter；保留 GPT Image 2 legacy compatibility 与原适配器文件路径。
- 强化 `CHANGE ONLY` / `PRESERVE EXACTLY`，明确修改区域、新状态和其余身份、几何、构图、光线与物件的保留边界；多轮优先一次修改一个有意义的变量。
- 明确 identity / wardrobe / object / location / composition / material / light 参考图职责，并尊重用户指定的优先级。
- 仅在 API 场景按任务考虑 [Flare](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare)（快速高质量生成）或 [Sunburst](https://developers.openai.com/api/docs/models/gpt-image-2.5-sunburst)（高精度编辑、较长生成时间）。Skill 不锁定 ChatGPT / Codex 底层模型，也不向普通用户输出 API 配置。
- 同步中英文 README、能力矩阵、编译规则与回归测试。导演库、风格卡、摄影卡与其他模型适配器保持不变。

## Upgrade

从 [v2.1.1 Release](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.1.1) 下载 `zy-cinematic-realism-v2.1.1.zip`，导入或解压其中唯一顶级目录 `zy-cinematic-realism/`。升级时用新目录完整替换旧版，避免同时安装多个同名副本。调用名仍为 `$zy-cinematic-realism`。

## License

继续采用 CC BY-NC 4.0；保留作者、许可证与仓库来源。历史版本与原有致谢保留。

---

## Previous release — v2.1.0

# 造梦师 v2.1.0

## Midjourney V8.2 Adapter Migration

**Midjourney Adapter 正式迁移至 V8.2 能力基线。**

本次发布不是把旧版本参数机械改成 `--v 8.2`，也不是一次简单的版本号替换。v2.1.0 重新核对当前 Midjourney 官方能力，并升级 Model Compiler、Transcode、参考图与编辑工作流，同时继续以 Scene Master 作为唯一事实源。

`MODEL SYNTAX MAY CHANGE. SCENE LOGIC MAY NOT.`

## Midjourney V8.2

当用户只写：

```text
Midjourney
MJ
编译成 Midjourney
```

现在都会默认进入当前 **Midjourney V8.2 Adapter**。除非用户明确指定 legacy target，默认路径不会回退到 V6、V6.1 或 V7。

V8.2 当前已经是 Midjourney 默认模型，因此 Adapter 的版本基线与 Prompt 中是否显式出现 `--v 8.2` 被视为两件事。只有完整 Discord Prompt、显式版本锁定或避免版本漂移时，才需要考虑附加版本参数。

## 更自然的 Prompt Compiler

Midjourney Prompt 不再被理解成旧式 keyword soup，也不会靠 `masterpiece`、`8K`、`ultra detailed` 或 `award-winning` 等质量形容词堆出“电影感”。

Scene Master 会优先保存：

- Story
- Action
- Camera
- Composition
- Light
- Space
- Material
- Aspect Ratio

同时继续保护人物身份、故事时刻、前中后景、视觉中心、观察位置、光源因果、时间、天气、道具与限制。只有这些事实被锁定后，才会压缩为简洁、具体、自然、关系明确的 V8.2 视觉表达。

## Imagine / Edit Model 分流

普通生成与已有图片编辑现在明确分开：

- **Imagine / generation**：用于新画面和不要求确定性保留的视觉探索。
- **V8.2 Edit Model**：用于保留人物或物体、更换背景、局部修改、inpainting、outpainting、透视变化、多参考图组合与视觉重组。

编辑请求不会再被强行改写成普通 `/imagine` Prompt，也不会承诺 prompt-only remix 可以像局部编辑一样确定性保留未修改区域。Omni Reference、Character Reference 和独立 Retexture 不再作为当前 V8.2 默认路径。

## Reference Strategy

v2.1.0 明确区分每类参考图的职责：

- **Image Prompt**：影响内容、构图与颜色关系。
- **Style Reference**：影响风格、质感、色板、媒介与审美语言，不作为人物身份锁。
- **Edit Model Reference**：用于把用户提供的人物、物体或场景带入编辑、组合与重构。
- **Moodboard / Personalization**：提供更广义的用户审美方向，不锁定场景事实、构图或身份。

Skill 不会自动虚构图片 URL、`--sref` code、参考权重、seed、profile 或 style code。

## Smarter Parameters

Raw、Stylize、Seed、Version、Aspect Ratio、Visible Text 与其他 Midjourney 参数全部改为 **need-driven**：

- `--raw` 只在需要更严格的 Prompt 执行、较少自动美化或精确电影控制时考虑，不再是默认电影感后缀。
- Stylize 根据 adherence 与 aesthetic interpretation 的目标决定；没有必要时不输出 `--s`，也不凭空编造数值。
- `--seed` 只用于初始噪声控制、测试和实验，不作为人物身份、风格或连续性锁。
- 可见短文字使用双引号表达，但不承诺复杂字体、长文本或精确排版绝对可靠。
- Aspect Ratio 严格继承 Scene Master；例如 2:3 仍编译为 `--ar 2:3`，不会擅自变成 9:16。
- 参数只出现在文本 Prompt 之后，且只加入当前 V8.2 明确支持并真正服务任务的控制项。

## Transcode

例如：

```text
GPT Image 2 → Midjourney
```

现在必须经过：

```text
Source Prompt → Scene Master → Transcode Lock → Midjourney V8.2 Adapter
```

它不再只是删除 GPT Image 2 的段落标题，再补几个 Midjourney 参数。Character、Scene、Story Beat、Action、Camera、Composition、Light、Props、Time、Weather、Aspect Ratio 与 Restrictions 会先锁定，再重新组织为 V8.2 原生表达，并在输出前检查 semantic drift。

Seedream 或 Nano Banana 转到 Midjourney 时同样从 Scene Master 独立编译，不进行 Prompt-to-Prompt 连环翻译。

## Regression Coverage

新增专门的 Midjourney V8.2 回归测试，覆盖：

- 默认 V8.2 路由与 legacy target 隔离
- GPT Image 2 → Midjourney V8.2 Transcode
- Raw 与非 Raw 决策
- Edit Model 路由
- Style Reference 职责
- 禁止虚构参考数据
- seed 与连续性边界
- Aspect Ratio 与 SD / HD 限制
- Visible Text

## Special Thanks / 特别感谢

README 正式加入长期保留的 Special Thanks / 特别感谢章节，记录参与测试、反馈、分享和支持「造梦师 / DREAM DIRECTOR」成长的朋友。

## Upgrade

下载 `zy-cinematic-realism-v2.1.0.zip`，解压或导入其中唯一的顶级文件夹 `zy-cinematic-realism/`。

如果从旧版本升级，请用新文件夹完整替换原有 `zy-cinematic-realism/`，不要同时安装多个同名副本。显式调用仍然是：

```text
请使用 $zy-cinematic-realism
```

## License

项目继续采用 CC BY-NC 4.0。个人学习与非商业创作可免费使用；分享改编版本时请保留作者、许可证与仓库来源，未经许可不得重新打包售卖或用于商业产品。
