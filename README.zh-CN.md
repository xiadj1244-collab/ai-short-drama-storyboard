# AI 短剧分镜 · 0.1.0

[English](README.md) · [直接看《最后一班》的四镜成稿](examples/last-shift.md) · [对应时间表](examples/last-shift.json)

**上一镜放在桌上的钥匙，下一镜怎么跑到左手里了？** 这个 Skill 可以从小说拆出镜头，也可以只给已有分镜查接戏。对白与画面分开排时，反应镜头可以切进去，声音不必重新播放。它不替代导演判断，不渲染、不上传，也不绑定视频平台。

## 第一次使用

解压后在 Codex 打开本文件夹，直接说「读取 SKILL.md，按下面要求做」。如果要在自己的项目里反复用，把完整文件夹放到该项目的 `.agents/skills/ai-short-drama-storyboard/`，确认下一层就是 SKILL.md。新会话可试：

> $ai-short-drama-storyboard 修鞋铺最后一天。梅把钥匙放下。门外女孩问：“师傅，我妈那双鞋，还能修吗？”梅看了一眼钥匙，又拿了起来。“能。” 做成 12 秒竖屏短剧，女孩不露脸，输出逐镜可复制提示词与可检查的接戏清单，不生成视频。

已有分镜时，只需说「保留我的镜号、对白和现有导演设定，只查时间、视线和道具衔接，给出最小改动」。无需上传私人剧本到公开仓库。

## 检查及局限

从本目录运行下面两条命令，也可交给 Codex 代跑。只有可选的检查器需要 Python 3.9 以上版本，无第三方依赖。

```sh
python3 scripts/check_board.py examples/last-shift.json
python3 -B -m unittest discover -s tests -v
```

示例应返回 `OK | 4 shots | 12000 ms | 4 cues`。复制一份 JSON，把 01-04 的 in.key 改成「梅左手」，应提示该镜与上镜的钥匙状态冲突。按[清单格式](references/ledger.md)换成自己的案例即可。

程序只能核对明确写出的状态和时间，不读画面、不判断演技，也不证明人物身份稳定。实录语速、动作可生成性及戏剧效果仍需[人工对照](tests/manual.md)。如需公开反馈，只提供可授权的最短复现场景和预期差异，不带原始私有素材。

## 使用边界

[Agentara 分镜方案](https://github.com/fanshuning/agentara-skills/blob/main/skills/aigc/video-storyboard/SKILL.md)交付分镜图和提示词稿，[AI Film Skills](https://github.com/nigo-studio/ai-film-skills)侧重特定视频模型的导演流程。本项目把重点放在生成前的逐镜交接、跨镜声轨及本地检查，可承接已有导演方案，不含其他 Skill 源码或私人制作文件。

## 许可证

本项目代码和文档采用 [MIT 许可证](LICENSE)。上游资料仍适用各自的许可证。
