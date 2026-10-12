# 我知道个der.skill

[首页](README.md) | [中文说明](README.zh-CN.md) | [English guide](README.en.md)

用佛系、摆烂或冷面短句，幽默退出被强行征求意见的对话；不装懂，不乱给建议。 保留原项目的整活、解压与反说教趣味。Python 使用本地规则，不需要 API Key、网络请求或模型下载。

## 快速开始

需要 Python 3.9+。从源码安装（仓库名不代表已发布到 PyPI）：

```sh
git clone https://github.com/Crazy4Lamb/iknowder.skill.git
cd iknowder.skill
python -m pip install .
```

```python
from iknowder import IknoWder

bot = IknoWder(mode='buddha', seed=7)
print(bot.say("怎么看"))
print(bot.explain("怎么看"))
print(bot.batch(["怎么看", "随便聊聊"]))
```

示例口吻（随机回复不保证逐字相同）：

> 不看不想不评价，我知道个 der。

## 模式与参数

mode: buddha / slacker / deadpan。seed 用于复现随机选择。未知模式或非法强度会抛出 ValueError，非字符串输入会抛出 TypeError，空字符串使用通用文案。

| 模式 | 通用口吻示例 |
|---|---|
| buddha | 我只是路过，知道个 der。 |
| slacker | 大脑已关机，有事明天再说。 |
| deadpan | 不知道。 |

## 场景识别

输入先按下表顺序匹配关键词；多个场景命中时使用第一类，否则使用 general。中英文关键词都能触发，但内置回复默认中文。explain 返回 category、matched、mode、intensity、engine，便于调试。

| 分类 | 关键词 |
|---|---|
| opinion | 怎么看, 怎么想, 看法, opinion, think |
| advice | 建议, 怎么办, 该怎么做, advice, should |
| knowledge | 懂吗, 明白吗, 知道吗, know, understand |
| reason | 为什么, 咋回事, 原因, why, reason |
| pressure | 负责, 必须, 应该, 为你好, 责任, pressure, responsibility |
| evaluation | 靠谱吗, 行不行, 厉害吗, 靠谱, reliable, good |

## 命令行与玩法

```sh
python -m iknowder "怎么看" --seed 7
python -m iknowder "怎么看" --seed 7 --json
```

用 --help 查看风格参数。也可用安装后的命令 iknowder，或 python main.py。

玩法：选择一个场景 → 切换模式 → 比较同一句话的不同口吻 → 调整强度（如支持）→ 固定 seed 复现输出。将输出当作角色文案或模拟练习，而非事实判断。

三个项目可组成一个娱乐对话：diewei 发出说教，iknowder 佛系退出，uknowder 表达反击或边界。各仓库独立安装，不会自动互相调用。

## 作为智能体 Skill

仓库根目录的 [SKILL.md](SKILL.md) 提供角色定位、模式选择和行为说明。将包含 SKILL.md 及说明文档的文件夹放入你的智能体支持的 skills 目录，或显式加载该文件。具体安装位置取决于客户端；这里不会自动安装到你的个人环境。

Python 是可复现的模板引擎；智能体则根据技能说明结合上下文生成文案。两者都不内置云端大模型调用。

## 开发与验证

```sh
python -m unittest -v test
python -m iknowder --help
```

模板、关键词在 iknowder/core.py；引擎在 _engine.py；命令行在 main.py。增加场景时同步补齐所有模式文案并更新测试。零运行时第三方依赖；源码安装需要 setuptools 构建工具。

保持原有 IknoWder 接口可用。此项目没有强度参数，按所选模式输出短句，不声称进行心理学或语义模型评分。

## 许可与用途

[MIT License](LICENSE)。这是讽刺、角色扮演和娱乐文案项目。表达对象是话术与情境，不编造真实个人信息，不生成威胁。认真求助时请退出角色，正常讨论事实与选择。
