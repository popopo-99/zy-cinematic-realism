**中文** | [English](README_EN.md)

# 造梦师 · DREAM DIRECTOR

**v3.0.0 正式版 · 从画风到动作**　[下载完整 ZIP](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip) · [SHA-256](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256) · [安装与升级](docs/getting-started.md) · [版本说明](RELEASE_NOTES.md) · [60 秒上手](#quick-start)

白鸽飞过镜头，观众下一眼看哪里？一颗锻歪的星星，怎么让人一眼认出它从天上落到了树顶？造梦师 3.0 从画面里找动作，帮你选首帧、写分镜，再看生成结果值不值得重做。

[七部原创短片的镜头笔记](zy-cinematic-realism/references/motion-cases.md) · [15 秒一镜到底](docs/examples/v3-motion/README.md) · [45 秒追逐拆解](docs/v3-motion.md) · [剧本实战](docs/titanic-story-to-frame.md) · [历史图库](#showcase)

> 请使用 `$zy-cinematic-realism`。我只有一张复古年历风的铁匠插画。让观众认出树顶的星星就是他刚才敲歪的那颗。25 秒，单首帧，只给可灵 4.5 提示词，保留纸纹和金线。

- **从首帧到审片**。用 [首帧指南](zy-cinematic-realism/references/first-frame.md) 判断分镜图怎么用，按 [动作设计](zy-cinematic-realism/references/motion-director.md) 编排镜头。拿到成片后，[按同一动作比较](zy-cinematic-realism/references/motion-review.md)，找出值得留的瞬间和最小修改范围。

- **专业摄影武器库与自然语言摄影引导（Camera & Lens Arsenal）**。可以说“背景更清楚”“像站在人物身边”，也可以直接指定摄影机、镜头、焦距和光圈。[53 项摄影语言](zy-cinematic-realism/references/camera-language-dictionary.md)、[器材与专业镜头库](zy-cinematic-realism/references/equipment-library.md)和[电影摄影案例库](zy-cinematic-realism/references/cinema-shot-library.md)按需联动，选择写入同一场景母版。[雪地西部片选型实录](docs/v2.7-camera-arsenal-snow-western.md) · [摄影设定指南](docs/capture-design.md)

  > 请使用 `$zy-cinematic-realism`，查 ARRI Signature Prime 35mm，说明主体清楚、焦外过渡柔和需要哪些条件。再查《1917》德军地下空间段落，附访谈来源并列明已核实的焦距及仍未知的光圈、人物距离。

- **Dream Decode 画风反推与媒介适配**。先明确参考图负责身份、构图还是画风，再提取造型、明暗、材质和色彩等视觉机制。需要跨画面复用时，可把获准迁移的规则保存为 Style Capsule，按动画、CG 或插画的表现逻辑应用。
- **统一交互与按需专业输出**。用自然语言开始，默认交付普通提示词。想先审阅摄影方案时说“先给我 Capture Plan”，想保存字段和颜色职责时可直接要求完整 Jury JSON Brief 与 HEX 色板。

安装完整 Skill 后，在 Codex 或支持 Skills 的 ChatGPT 对话中输入下面这段。拿到提示词后，复制到 Seedream 5.5 生成。

```text
请使用 $zy-cinematic-realism：
白天树林里的人像，眼睛清楚，背景也能认出树，21:9。
器材你决定，直接给我 Seedream 5.5 普通提示词。
```

[一句话上手](docs/v2.7-quick-start.md) · [Jury 贡献与来源](docs/capture-design-credits.md) · [v2.6.0 历史说明](RELEASE_NOTES.md#造梦师-v260--从画面到资产)

![两个侦探在失败后的夜班公交车上沉默而坐](docs/images/hero-night-bus.webp)

<sub>作者此前的 AIGC 作品：用人物距离、座椅遮挡和实际光源表达一次失败后的沉默。展示方法方向，未重新生成为 v2.4 测试结果。[查看原图](docs/images/hero-night-bus.png)</sub>

这是给 ChatGPT / Codex 使用的视觉创作 Skill。你会得到可复制的 Prompt，必要时加上简短的画面决定、解梦卡或连续组图设定。它负责方案与提示词；实际生图需要你所用环境的生图功能，不因安装而自动调用 API 或锁定底层模型。

技术名称与调用名保持兼容：`zy-cinematic-realism` / `$zy-cinematic-realism`。

<a id="input-card"></a>
<a id="quick-start"></a>
## 60 秒上手

安装完成后，复制这一句开始：

```text
请使用 $zy-cinematic-realism：
雨夜便利店里，一个刚下班的女人双手握着热咖啡，不看镜头。
直接给我 Midjourney 提示词。
```

先说你想画什么。人物、动作、地点和已经确定的模型可以直接写进一句话，固定景别、光线或画幅按需补充。

接着自然地修改，不必记住模式名：

```text
人物、动作和光线保留。
只把机位移到雨棚外，隔着玻璃观察。
```

只想复制 Prompt：加上“只给 Prompt”。想深入设计：要求展开 Scene Master（场景母版）、导演四轴或连续性设定。它会沿用对话中已确定的模型；未知且影响编译时才询问一次，也可以说“先给模型中立版本”。

**还没安装？** 看[完整安装教程](docs/getting-started.md)。没有 Skills 入口，可以复制[自包含聊天入门版](docs/chat-starter-zh.md)；基础聊天版不包含完整导演库和模型参数适配器。

## 同一画风，两种输出 · 天文台案例

同一个天文台场景分别编译为普通提示词，以及 Jury JSON Brief + 15 色 HEX。每组各生成一张，公开案例提供原始输入和观察记录。原图已核对归档，公开展示权限待确认。[查看原始提示词和观察](docs/v2.7-style-output-case.md) · [60 秒教程](docs/v2.7-video-tutorial.md)

## 视觉对照图库 · 现有真实案例

以下是已公开的历史生成案例。各组链接通往原始记录，可查阅当时的条件和证据边界。

### 同一个 Scene Master，四种模型解释（v2.0.0 历史样张）

<table>
<tr>
<td width="50%"><img src="docs/images/v2/model-compiler-gpt-image-2.webp" alt="GPT Image 2 对同一场景的历史解释" width="260"><br><strong>GPT Image 2</strong></td>
<td width="50%"><img src="docs/images/v2/model-compiler-midjourney.webp" alt="Midjourney 对同一场景的历史解释" width="260"><br><strong>Midjourney</strong></td>
</tr>
<tr>
<td><img src="docs/images/v2/model-compiler-seedream-5-pro.webp" alt="Seedream 5.0 Pro 对同一场景的历史解释" width="260"><br><strong>Seedream 5.0 Pro</strong></td>
<td><img src="docs/images/v2/model-compiler-nano-banana.webp" alt="Nano Banana 对同一场景的历史解释" width="260"><br><strong>Nano Banana</strong></td>
</tr>
</table>

样张展示四个模型如何解释同一场景，保留当时的模型标注。样张数量和条件不足以支持模型排名。[查看四模型原始对照说明](docs/model-comparison.md)

<a id="historical-director-comparison"></a>
### 同一证据室，一组基准与五种导演参考（v1.2.0 历史样张）

<table>
<tr>
<td width="33%"><img src="docs/images/director-style-comparison/baseline.webp" alt="无导演基准" width="100%"><br><strong>无导演基准</strong></td>
<td width="33%"><img src="docs/images/director-style-comparison/wong-kar-wai.webp" alt="王家卫参考" width="100%"><br><strong>王家卫</strong></td>
<td width="33%"><img src="docs/images/director-style-comparison/stanley-kubrick.webp" alt="斯坦利·库布里克参考" width="100%"><br><strong>库布里克</strong></td>
</tr>
<tr>
<td><img src="docs/images/director-style-comparison/denis-villeneuve.webp" alt="丹尼斯·维伦纽瓦参考" width="100%"><br><strong>维伦纽瓦</strong></td>
<td><img src="docs/images/director-style-comparison/david-fincher.webp" alt="大卫·芬奇参考" width="100%"><br><strong>芬奇</strong></td>
<td><img src="docs/images/director-style-comparison/terrence-malick.webp" alt="泰伦斯·马力克参考" width="100%"><br><strong>马力克</strong></td>
</tr>
</table>

六组沿用同一证据室场景。五组导演参考按 v1.2.0 的历史强烈模式生成。[查看六组完整提示词、固定条件与历史说明](docs/director-style-comparison.md)

<a id="core-workflows"></a>
<a id="continuity"></a>
<a id="prompt-doctor"></a>
<a id="use-cases"></a>
## 从你手上的材料开始

- **故事 / 剧本**：“先做给导演讨论的场景美术概念。” / “挑人物关系变化的关键画面。”<br>→ 美术概念讨论空间、材料、人物造型、道具与光线的候选设计；叙事关键画面表现一个具体瞬间

- **想法**：“两个侦探审讯失败后坐夜班公交回警局，给我电影单帧 Prompt。”<br>→ 简短画面决定与目标模型 Prompt

- **参考**：“图一只参考颜色，图二参考构图；内容换成凌晨修表的老人。”<br>→ 参考职责、核心规律与新场景 Prompt

- **修复**：“人物和构图对了，只修灯光太像广告的问题。”<br>→ 最多三个主导问题与局部修复指令

- **资产包**：“这张的方向定了，后面要反打和证物近景，先准备必要素材。”<br>→ 按镜头需要复用或补充参考，限定每张图的职责，记录候选设计和道具状态

- **组图**：“做八张女骑士下班组图，脸、盔甲、车库和光源保持一致。”<br>→ 连续性设定、镜头列表与每镜变化

- **变化**：“场景不变，转为 Seedream。” / “只换机位。”<br>→ 转码或单变量变体

- **继续**：“整理项目交接卡，记录已经接受的改动和下一步。”<br>→ 可复制到新对话的完整项目状态

参考图只按你指定的职责参与；纸本插画不会默认变成摄影，角色参考也不会自动接管画风。解梦只分析图像时不会强行输出 Prompt。

已有故事或剧本，一句话说明这次想做什么即可。只分析时就只交分析；美术方案或关键画面计划需要再编译成目标模型 Prompt，Skill 不自动生图。

<a id="asset-pack"></a>
## 从认可画面到下一镜

人物、道具和空间已经有了方向，接下来判断反打、背面、手部或新场景还缺什么参考。角色页可以清楚展示衣着，正式镜头仍沿用你的视觉语言。

```text
请使用 $zy-cinematic-realism：
这张的影调可以继续，后面要背面下车和证物近景。
先准备必要资产的方案与 Prompt，不要生图。
未展示的背部和鞋标为候选设计，已有参考能用就复用。
```

[《末班证词》完整试作](docs/last-bus-testimony-asset-pack.md)：从影调纠正、按职责使用人物与证物，到近景、反打、黎明街头和局部修复。用户已确认这一组结果可以；这是一个定性案例，尚未证明普遍增益。纽约、复古暗调和宽画幅均属于本例的选择。

<a id="story-to-frame"></a>
## 剧本实战：《泰坦尼克号》三等舱舞会

从生涩地跟随，到脱鞋后主动投入，再到桌边被接住后笑起来。先读人物变化，再开发共同的视觉世界，把动作和关系转成关键画面。

这三张是 v2.5 时期的视觉开发回图。P01 是用户认可的视觉方向，后续 P02、P03 经用户确认可用。[实战过程、提示词与回图记录](docs/titanic-story-to-frame.md) · [v2.5 验证范围](docs/validation-v2.5.md)

<table>
<tr>
<td width="33%"><img src="docs/images/titanic-story-to-frame/accepted-p01.webp" alt="P01 三等舱舞会视觉方向" width="100%"><br><strong>P01 · 舞会视觉基准</strong></td>
<td width="33%"><img src="docs/images/titanic-story-to-frame/accepted-p02.webp" alt="P02 主动牵手前行" width="100%"><br><strong>P02 · 主动入场</strong></td>
<td width="33%"><img src="docs/images/titanic-story-to-frame/accepted-p03.webp" alt="P03 桌边相笑" width="100%"><br><strong>P03 · 桌边相笑</strong></td>
</tr>
</table>

### 原创短故事：美术概念与关系关键画面

[《最后一张照片》试用记录](docs/last-photo-art-development.md)：从空椅邀请、靠肩小笑到无人空间美术，三张后续外部回图已获用户确认可用于案例。可以看到美术概念与关系关键画面的不同用途；具体拍摄设计仍可调整。

<a id="showcase"></a>
## 三种方式，看见方法

### ① 从故事里选一个具体瞬间

桌灯、没喝完的咖啡和门口观察的位置，说明案件还没有结束。动作、空间和光源先成立，镜头与胶片词最后加入。等待和余波是可选方法；你要晴天里的快乐、庆典或动作高潮时，会保留那个方向。[查看深夜公寓画面](docs/images/scene-private-aftermath.webp)

```text
请使用 $zy-cinematic-realism：
一个侦探深夜回家，外套还没脱，坐在台灯旁再次核对案件文件。
摄影机在门口平视，给我模型中立 Prompt，只用实际光源。
```

[查看更多故事瞬间、拳击与历史展示](docs/visual-guide.md)。图片是作者既有作品，调用示例供复用，不承诺重新生成完全相同的图。

<a id="director-method"></a>
<a id="creative-grammar"></a>
### ② 用导演的方法改变观看方式

证据室的无导演基准突出调查动作，王家卫参考借反射与遮挡组织人物关系。[查看同一证据室的历史对照](#historical-director-comparison)

v2.4 尊重 **轻微 / 明确 / 强烈**；不指定时默认明确。轻微选择少量兼容特征，强烈也只改变未锁定的决定。你固定的动作、机位、构图和光源不会为了制造差异被重选。

```text
请使用 $zy-cinematic-realism：
年轻警察在停电后的录像厅寻找磁带，轻微参考刁亦男。
中景、人物正在翻找磁带、机位在门口，这些保留。给我 MJ Prompt。
```

[38 位导演索引](zy-cinematic-realism/references/directors/index.md) · [强度与锁定规则](zy-cinematic-realism/references/director-routing.md) · [六组历史完整调用与 Prompt](docs/director-style-comparison.md)

<a id="dream-decode"></a>
### ③ 解梦：带走规律，换掉内容

以封面的夜班公交为参考，可以讨论冷色实际光源与小面积暖色亮点、人物与空间的关系、玻璃反射和选择性可见度；公交、侦探和座椅不必一起搬到新场景。

```text
请使用 $zy-cinematic-realism：
只参考所附夜班公交图的色彩、曝光和材质关系。
新场景是一个老人凌晨在修表铺里合上怀表；胸像中景已锁定。
不要带入公交、侦探或原来的服装。先解梦，再给模型中立 Prompt。
```

[查看参考图、五条核心梦律、完整复用卡与迁移 Prompt](docs/dream-decode-example.md)。**这是基于实际参考图的文本示例，迁移图尚未生成；不作为 v2.4 的图像效果对照。**

在当前对话中可以继续引用刚才的解梦卡；新对话必须重新提供完整卡片。需要身份参考或图像编辑时，还要重新附上可访问的图片。

<a id="install-codex"></a>
<a id="use-chatgpt"></a>
<a id="install"></a>
## 安装与升级

| 环境 | 入口 |
| --- | --- |
| Codex | [从 GitHub 或本地文件夹安装](docs/getting-started.md#install-codex) |
| ChatGPT 有 Skills 入口 | [上传完整安装 ZIP](docs/getting-started.md#use-chatgpt) |
| 没有 Skills 入口 | [自包含聊天入门版](docs/chat-starter-zh.md)，基础能力可直接粘贴 |

下载 [v3.0.0 完整安装包](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip)（[SHA-256 校验文件](https://github.com/popopo-99/zy-cinematic-realism/releases/download/v3.0.0/zy-cinematic-realism-v3.0.0.zip.sha256)），或从 [main 分支](https://github.com/popopo-99/zy-cinematic-realism/tree/main/zy-cinematic-realism)安装完整源码。升级和兼容性见[版本说明](RELEASE_NOTES.md)。

安装包只有一层顶级 `zy-cinematic-realism/` 文件夹。升级时完整替换旧目录，避免同时安装同名副本。**只复制 SKILL.md 无法带上它引用的完整方法库。**

<a id="model-router"></a>
<a id="model-comparison"></a>
<a id="advanced"></a>
## 进阶阅读

`场景母版 + 视觉规律 → 独立模型编译 → 结果修复`

故事或剧本先读懂人物变化，再按本次用途开发场景美术概念或叙事关键画面，最后接入上述流程。

模型语言可以变，已锁定的场景事实不能偷偷变。

| 想深入哪里 | 文档 |
| --- | --- |
| 从故事开发美术概念或叙事关键画面 | [Story to Frame 工作流](zy-cinematic-realism/references/story-visual-development.md) · [《泰坦尼克号》实战](docs/titanic-story-to-frame.md) |
| 故事瞬间、导演与摄影方法 | [视觉指南与历史作品](docs/visual-guide.md) |
| 参考职责、媒介与解梦 | [解梦工作流](zy-cinematic-realism/references/dream-decode.md) · [解梦卡](zy-cinematic-realism/references/decode-card.md) |
| 持续修改与跨对话恢复 | [项目交接卡](zy-cinematic-realism/references/project-handoff.md) |
| 准备后续镜头的视觉参考 | [Asset Pack 工作流](zy-cinematic-realism/references/asset-pack.md) · [实际案例](docs/last-bus-testimony-asset-pack.md) |
| 连续组图 | [Continuity Bible](zy-cinematic-realism/references/continuity-cards.md) |
| 局部修复 | [Prompt Doctor](zy-cinematic-realism/references/result-repair.md) |
| 模型编译与选择 | [Model Compiler](zy-cinematic-realism/references/prompt-compiler.md) · [Model Router](zy-cinematic-realism/references/model-routing.md) |
| 四模型历史图片对照 | [同一个 Scene Master 的解释](docs/model-comparison.md) |
| 本次升级与版本历史 | [版本说明](RELEASE_NOTES.md) · [CHANGELOG](CHANGELOG.md) |

视频支持 [可灵 4.5 Preview](zy-cinematic-realism/references/models/kling-45.md) 提示词和模型中立分镜。图像支持 GPT Image 2.5（兼容明确指定的 GPT Image 2）、Midjourney V9 (V8.2 Edit Model)、Seedream 5.5、明确指定的 Seedream 5.0 Pro、Nano Banana 和模型中立流程。适配器记录资料核对日期，实际控件以所用界面为准。

<a id="repository-structure"></a>
<a id="validation"></a>
## 验证状态

七案复盘来自 13 条历史样片，含《目送》的失败分析。重写片段未用 3.0 重新生成。自动测试检查安装包、文档和工作流程。

v2.7 的摄影选型实录属于真实文本调用，天文台案例另有用户提交的单次成像观察。v2.6 从画面到资产的独立文字试用、图像修订和用户认可继续保留。

**个案展示与普遍增益分开判断。** 历史作品不是本次升级的重测结果；手动回归中的 Expected 是预期行为，不是执行记录。新案例的生成、比较与检查状态见验证记录。

[v3.0 验证范围](RELEASE_NOTES.md#validation-scope) · [v2.7 验证范围](RELEASE_NOTES.md#validation-v27) · [v2.6 验证记录](docs/validation-v2.6.md) · [v2.5 验证历史](docs/validation-v2.5.md) · [v2.4 验证历史](docs/validation-v2.4.md) · [完整手动回归与图像对照协议](zy-cinematic-realism/tests/manual-regression.md)

仓库根目录保存教程与作品；`zy-cinematic-realism/` 是可安装 Skill 本体。`scripts/` 提供静态校验与打包脚本，ZIP 不携带作品图库。

<a id="community"></a>
## 一起维护造梦师

感谢 Jury 为造梦师摄影设定提供的迭代方案、器材研究、结构化摄影字段和实践反馈。[Jury 的贡献与资料来源](docs/capture-design-credits.md)

感谢参与测试、反馈、分享和支持项目的每一位朋友。[完整 Special Thanks 名单与社区插画](docs/community.md)持续保留。

反馈时附上输入、目标模型、参考图职责、实际结果和最想保留的部分，会更容易定位问题。[提交 Issue](https://github.com/popopo-99/zy-cinematic-realism/issues)

<a id="license"></a>
## 使用与授权

作者：**ZY / popopo-99**。项目采用 [CC BY-NC 4.0](LICENSE)；个人学习与非商业创作、保留署名和来源的改编分享按许可证进行。商业使用或重新打包售卖需按[完整授权说明](docs/licensing.md)联系作者。Skill 生成的具体 Prompt 和作品不自动归项目作者所有。

[署名、限制与商业联系](docs/licensing.md) · [NOTICE](NOTICE.md)

> 先让画面成为故事中的一个具体瞬间，再考虑它使用什么镜头和胶片。
