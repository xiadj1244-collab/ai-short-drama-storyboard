# AI Short Drama Storyboard · 0.1.0

[简体中文](README.zh-CN.md) · [Original worked scene](examples/last-shift.md) · [Editable timeline](examples/last-shift.json)

**Catch the key that changes hands between cuts.** This Chinese-first Agent Skill turns dramatic prose into a timed shot plan, or audits one you already have. It separates the edit timeline from the audio tracks so a line can continue over a reaction cut without being replayed. It does not render, upload or require a video service.

### Try it

Open this folder as a project and ask your agent to read `SKILL.md` and follow the prompt below. For automatic discovery, place this folder, **named ai-short-drama-storyboard**, in the project's `.agents/skills/` directory. Start a fresh session and invoke the skill:

> $ai-short-drama-storyboard Plan a 12-second vertical drama. On the last night of her shoe repair shop, Mei puts down the key. A girl outside asks, “Can you still fix my mother's shoes?” Mei looks at the key and picks it up again. “Yes.” Never show the girl. Include a checkable continuity ledger. Do not render.

Expect a scene contract, timed shot prompts, sound cues and edit handoffs. If the agent lacks skill discovery, use the direct-file route above. Only the optional checker needs Python 3.9+ (standard library, no installation or network).

### Verify

Run from this folder:

```sh
python3 scripts/check_board.py examples/last-shift.json
python3 -B -m unittest discover -s tests -v
```

Expected sample: `OK | 4 shots | 12000 ms | 4 cues`. To use your own plan, see [ledger rules](references/ledger.md). A shot needs an id, integer start/end milliseconds, and incoming/outgoing string maps covering the same state keys. Explain any change in a nonempty change field. Adjacent states must match exactly. Sound cues may bridge cuts or overlap on different tracks.

The checker detects explicit state discontinuities, gaps, overlaps and invalid durations. It cannot infer unrecorded changes, authenticate a human identity, judge acting or verify spoken pace. An OK is not evidence of better footage.

### Manual comparison

Use the same author-approved scene and fixed duration with and without this skill in two clean sessions. Match model, tools and budget. Have a blind reviewer mark each dimension pass/fail: all lines intact; read-aloud timing fits; hidden subject stays unseen; prop handoffs make sense; each generation unit is performable. Preserve failures and note any ties. Test a second scene with a different aspect ratio. See [repeatable cases](tests/manual.md).

### Scope and related work

[Agentara's storyboard skill](https://github.com/fanshuning/agentara-skills/blob/main/skills/aigc/video-storyboard/SKILL.md) pairs a board image with a prompt script. [AI Film Skills](https://github.com/nigo-studio/ai-film-skills) describes a Seedance-focused pipeline. Here the standalone deliverable is a model-neutral edit plan with a local continuity check. Existing directing notes can remain the creative source of truth. No third-party skill or private production files are bundled.

## License

Project code and documentation are available under the [MIT License](LICENSE). Upstream materials retain their own licenses.
