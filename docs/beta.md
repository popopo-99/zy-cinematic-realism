# 造梦师 3.0 Beta 2 · 公开试用

[下载安装包](https://github.com/popopo-99/zy-cinematic-realism/raw/refs/heads/beta/downloads/DreamDirector-3.0-Beta2.zip) · [SHA-256](../downloads/DreamDirector-3.0-Beta2.zip.sha256) · [15 秒原创练习](examples/v3-motion/README.md) · [45 秒成片复盘](v3-motion.md)

这一版可以帮你选首帧、设计镜头、决定是否需要尾帧，再比较两条成片，找出值得保留和需要修改的地方。兼容此前的出图工作流。当前开放的是提示词与审片工作流，真实模型对照待测。生成服务、账号和积分另备。

## 安装与回退

1. 下载上方单独的 ZIP，保持压缩状态。支持导入 Skill ZIP 的客户端可以直接导入。手动安装时只复制解压后的 `zy-cinematic-realism` 完整目录。源码安装选 `beta` 分支的同名子目录。
2. 2.7、Beta 1 和 Beta 2 共用调用名。已安装旧版时先备份，使用独立环境或替换整个旧目录，避免混合安装。重新加载后查看 `SKILL.md` 中的 `Development preview: v3.0.0-beta.2`。
3. 要回退，移除新版并恢复备份，或安装 [Beta 1](https://github.com/popopo-99/zy-cinematic-realism/raw/refs/heads/beta/downloads/DreamDirector-3.0-Beta1.zip) 或 [2.7 正式版](https://github.com/popopo-99/zy-cinematic-realism/releases/tag/v2.7.0)。

## 第一次试用，不需要生成积分

> 用造梦师帮我选一张做 15 秒片头。同一个人物沿玻璃外墙下坠，接下来要踩墙奔跑。A 已经踩实，B 鞋底离右侧窗框还有一小段，C 裁掉了脚。只有这些文字描述，直接选一张并说清第一步动作。

预期选 B，说明依据来自文字描述。接着发下面这句。

> 沿用 B。可灵 4.5，竖屏 15 秒，只用首帧，一镜到底，无声。踩稳后让墙变成脚下的跑道，更大胆一点。只给执行词。

检查能否看清先承重、后翻转，整段没有暗切、额外对白、MJ 参数或解释。要求拆解时再看 [首帧与完整候选词](examples/v3-motion/README.md)。

## 带两条原创样片试用

> 这两版哪条值得上高清？按同一个动作对齐。说出时间、保留的精彩瞬间和一个下一步。没有听到声音就标明未核。

反馈时请写明版本、客户端、输入模式、预期与实际表现。只附自己有权公开的材料，去掉账号、隐私与未公开项目内容。

## English

Install the standalone ZIP above or copy only the `zy-cinematic-realism` folder from `beta`. Back up the existing folder and replace it as a unit. Stable and both betas use the same name. Reload and verify `v3.0.0-beta.2` in SKILL.md. Restore the backup or use either older download above to roll back.

Try “Choose the best opening for a wall run. A has planted the foot, B is about to plant and C crops out the foot. Use only these descriptions.” Then ask for a silent, continuous 15-second shot in which the wall becomes the floor. Check for a readable foot plant and an unbroken turn. External rendering and credits are separate. Live comparison trials are pending.
