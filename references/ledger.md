# 时间和接戏清单 / Continuity ledger

适用于需要机器检查的交付。只用 UTF-8 JSON、整数毫秒、半开区间 [start_ms, end_ms)。从镜号和节拍表反写，不假定镜头等长。

- target_ms：成片总时长。shots：按剪辑顺序给 id、start_ms、end_ms、in、out。首镜从零开始；无空隙或重叠，叠化按剪辑决定点计一次。插入空镜也占时间。
- in/out：非空字符串键值表，同一组键贯穿全部镜头，如 key、axis。只记持续存在的叙事状态，不把看不见写成不存在。整段有意跳时，另起清单或加独立过场交代变化。状态变化要填 change 描述发生了什么。文字使用同一套标准值，不用同义词混写。
- audio：可空列表。每条记录 track、text、start_ms、end_ms。对白按说话人分轨，环境/音效另轨。区间可以跨镜，同一轨不能重叠；有意叠音分轨。开口与停顿仍需试读确认。

从本 Skill 根目录运行 `python3 scripts/check_board.py examples/last-shift.json`，将路径换成自己的清单。退出码 0 表示结构和显式状态通过，1 表示数据无效。它不读取图片，不评价台词、节奏、美学或实际画面；未登记的错误无法检出。对照 [原创样例](../examples/last-shift.md)。
