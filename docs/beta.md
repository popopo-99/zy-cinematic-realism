# 造梦师 3.0 Beta 3 · 历史归档

当前版本请看 [3.0 正式版安装指南](getting-started.md) 和 [七案镜头笔记](../zy-cinematic-realism/references/motion-cases.md)。仅在需要复现旧版本时使用下面的下载。

[下载安装包](https://github.com/popopo-99/zy-cinematic-realism/raw/refs/heads/beta/downloads/DreamDirector-3.0-Beta3.zip) · [SHA-256](../downloads/DreamDirector-3.0-Beta3.zip.sha256) · [七个试用场景](beta3-cases.md) · [15 秒原创练习](examples/v3-motion/README.md) · [45 秒成片复盘](v3-motion.md)

这一版把参考图中的形状、材质与构图写成动作。它能区分给导演看的分镜和真正要上传的首帧，也会分别回答“哪条值得留”和“是否值得上高清”。沿用出图、局部精修和影片提示词工作流。生成服务、账号和积分另备。

## 安装与回退

1. 使用上方的独立 ZIP。支持导入 Skill ZIP 的客户端可以直接导入。手动安装时复制解压后的整个 `zy-cinematic-realism` 目录。源码安装选 `beta` 分支的同名子目录。
2. 2.7 与各测试版共用调用名。先备份当前目录，再整体替换，避免两版内容混用。重新加载后，核对 `SKILL.md` 中的 `Development preview: v3.0.0-beta.3` 和显示名“造梦师 · Dream Director 3.0 Beta 3”。文件中的 2.7 标注指当时的正式版。
3. 回退时恢复备份，或重新安装 [Beta 2](https://github.com/popopo-99/zy-cinematic-realism/raw/refs/heads/beta/downloads/DreamDirector-3.0-Beta2.zip) · [Beta 1](https://github.com/popopo-99/zy-cinematic-realism/raw/refs/heads/beta/downloads/DreamDirector-3.0-Beta1.zip) · [2.7 正式版](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.7.0)。

## 三道不需要生成积分的试用题

**首帧怎么放**

> 造梦师，我有一张竖排三格分镜。上格是电车，中格是几张朝它望去的脸，下格是俯视高架。入口只有首尾帧，第一帧必须满屏电车。该怎么放？只给操作。

单独再试“第一帧就要同时出现这三格，随后中格展开”。两次的首帧选择应当不同。

**让风格决定动作**

> 我有一幅套色木刻，折帆上是很密的平行线。只改风吹过船帆、帆影露出小船这两秒，保留墨色。只给动作词。

检查画面里哪部分发生了变化，线条和折痕怎样延续。只要执行词时不应多出分析表。

**决定是否追加费用**

> 前景两台机器先后打开了下颌，最后一个远处的动作在手机上只剩一小团白汽。客户要静音播放，还必须看出动作传到了远处。能付费上高清吗？

先看现片能否满足要求。另测所有必要动作都已复核、交付只差像素的情况。应能给出不同的花费建议。

反馈时说明版本、入口、预期以及实际差异。仅附自己有权公开的内容，去掉账号、私链和未发布素材。测试范围见[验证说明](beta3-cases.md#validation)。

## English

Use the standalone ZIP or copy only the complete `zy-cinematic-realism` folder from the `beta` branch. Back up the previous installation and replace the folder as a unit. Reload the client and check for `Development preview: v3.0.0-beta.3` in SKILL.md. Restore the backup or use the Beta 2 link above to roll back.

Try the same storyboard twice. Ask for a full-screen opening, then a deliberate three-panel opening. The input recommendation should change. For a silent film, check that a required distant reaction is visible on a phone before spending on HD. Rendering is separate.
