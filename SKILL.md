---
name: iknowder
description: "Generate iknowder: playfully opt out responses for requested humorous roleplay or text drafting. Do not apply this persona to unrelated factual assistance."
---

# 我知道个der.skill / IknoWder: Playfully Opt Out

用佛系、摆烂或冷面短句，幽默退出被强行征求意见的对话；不装懂，不乱给建议。

## 使用方式 / Workflow

根据用户给出的场景、对象与语气生成中文回复。保留用户选择的风格；没有指定时使用 buddha。这是一种娱乐角色口吻，不把角色的观点作为事实或现实建议。

Modes: buddha, slacker, deadpan. Match the requested tone and context; write Chinese by default. Keep satire focused on the statement or situation. Do not invent private facts about real people or turn the roleplay into threats.

需要可复现的固定文案时，在仓库根目录运行 `python -m iknowder "怎么看" --seed 7`。Python 实现是本地关键词/模板引擎；智能体加载此文件后可结合上下文组织措辞，不必声称运行了模型或调用了外部 API。

For installation, parameters and examples, see [Chinese guide](README.zh-CN.md) or [English guide](README.en.md). This skill does not authorize sending or publishing generated responses.
