# IknoWder: Playfully Opt Out

[Overview](README.md) | [中文说明](README.zh-CN.md) | [English guide](README.en.md)

A humorous opt-out response generator for unwanted opinions and advice: relaxed, slacker or deadpan, without pretending to know. Preserves the original humorous, stress-relieving persona. Python runs locally with keyword rules and templates: no API key, model download or network call.

## Install and use

Requires Python 3.9+. Install from this repository; a repository name does not imply a published PyPI package.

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

Example tone (random choices may differ):

> 不看不想不评价，我知道个 der。

## Modes and API

mode: buddha / slacker / deadpan. seed controls reproducible random selection. Invalid modes/strength raise ValueError; non-string inputs raise TypeError. Blank input falls back to general responses.

| Mode | Example tone (Chinese output) |
|---|---|
| buddha | 我只是路过，知道个 der。 |
| slacker | 大脑已关机，有事明天再说。 |
| deadpan | 不知道。 |

The supported methods are say(text), batch(iterable) and explain(text).  explain returns category, matched, mode, intensity and engine. batch returns a list of replies in input order.

## Scenario routing

Keywords are matched in the order below; the first matching category wins. Unmatched text uses general. English keywords are supported, while built-in output is Chinese.

| Category | Keywords |
|---|---|
| opinion | 怎么看, 怎么想, 看法, opinion, think |
| advice | 建议, 怎么办, 该怎么做, advice, should |
| knowledge | 懂吗, 明白吗, 知道吗, know, understand |
| reason | 为什么, 咋回事, 原因, why, reason |
| pressure | 负责, 必须, 应该, 为你好, 责任, pressure, responsibility |
| evaluation | 靠谱吗, 行不行, 厉害吗, 靠谱, reliable, good |

## CLI and play

```sh
python -m iknowder "怎么看" --seed 7
python -m iknowder "怎么看" --seed 7 --json
```

Run --help for mode options. The installed command iknowder and python main.py use the same CLI.

Choose a scenario, compare modes, adjust strength where supported, then use a fixed seed to reproduce results. These are character lines, not factual assessments. This project has no strength parameter; the selected mode controls its short responses. It does not provide psychological scores.

The three independent projects can form a comic exchange: diewei lectures, iknowder opts out, and uknowder pushes back or states a boundary. They do not call each other automatically.

## Agent skill

[SKILL.md](SKILL.md) defines persona, mode choice and contextual behavior. Put the folder containing SKILL.md and its guides in a skill directory supported by your client, or load it explicitly. Client-specific installation paths vary; this repository does not install itself into a personal assistant environment.

The Python implementation is a deterministic-seed template engine; an agent following SKILL.md can compose contextual wording. Neither includes a cloud-model integration.

## Development

```sh
python -m unittest -v test
python -m iknowder --help
```

Keywords/templates: iknowder/core.py. Engine: _engine.py. CLI: main.py. Add entries for every mode when adding categories, then update behavior tests. No third-party runtime dependencies; source builds use setuptools. The existing IknoWder API remains supported.

## License and intent

[MIT License](LICENSE). Intended for satire, roleplay and entertainment. Keep responses focused on statements/situations without invented private facts or threats. Leave the persona for serious requests and discuss facts and choices normally.
