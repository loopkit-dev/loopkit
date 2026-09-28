<p align="center"><img src="assets/logo.svg" width="96" height="96" alt="LoopKit logo"></p>

# LoopKit

[English](./README.md) | 简体中文

LoopKit 是面向 AI 编码 Agent 的控制层。它会把开放式请求变成一个有边界的执行循环：执行任务、根据真实证据检查结果，然后决定 `pass`、调整策略后 `retry`、`backtrack`、进入 `human_gate`、`fail` 或 `complete`。

当你希望 Agent 持续推进，直到结果真的被测试、构建、review findings 或其他明确验收信号支持时，就可以使用 LoopKit。

## 快速概览

| 项目 | LoopKit 的答案 |
|---|---|
| 它是什么 | 一个 Skill，加上一组用于有边界 Agent 执行的 workflow / runtime specs |
| 它控制什么 | 阶段顺序、尝试次数、evaluator evidence、retries、backtracks 和 human gates |
| 你输入什么 | `$loopkit <goal>. Acceptance: <evidence>. Limits: <bounds>.` |
| 你会得到什么 | 固定格式的进度行，展示 stage、attempt、decision 和 evidence |
| 它不是什么 | 托管服务、后台 daemon、调度器，或测试体系的替代品 |

## 选择你的路径

| 你想要... | 去这里 | 第一步 |
|---|---|---|
| 在项目中安装 LoopKit | [快速开始](#快速开始) | 运行 `npx skills add loopkit-dev/loopkit` |
| 更新已安装的 LoopKit | [更新 LoopKit](#更新-loopkit) | 运行 `npx skills update loopkit` |
| 看 v4.2 改了什么 | [v4.2 更新内容](#v42-更新内容) | 读五项改动 |
| 让 Codex 或其他 Agent 循环执行任务 | [在 Codex 或其他 Agent 中使用](#2-在-codex-或其他-agent-中使用) | 复制 `$loopkit` prompt |
| 理解 LoopKit 如何决定下一步 | [核心概念](#核心概念) | 阅读六个 runtime decisions |
| 维护这个仓库 | [仓库工作流](#仓库工作流) | 运行 `python3 scripts/validate_project.py` |
| 上传到 ChatGPT Project | [ChatGPT Project 配置](#chatgpt-project-配置) | 使用 `dist/` 下的生成文件 |

## 复制即用

在项目中安装：

```bash
npx skills add loopkit-dev/loopkit
```

然后让你的 Agent 使用它：

```text
$loopkit Implement rate limiting on /api/search.
Run tests each attempt, retry at most three times, then review the result.
Stop and ask me before touching production.
```

预期进度输出类似：

```text
implementation  attempt 1  →  retry       tests failed, strategy changed: narrow the fix
implementation  attempt 2  →  pass        validation command passed
review          attempt 1  →  pass        no blocking findings
                           →  complete
```

## v4.2 更新内容

| 改动 | 你会注意到 |
|---|---|
| **Skill 自带全部规则** | 安装后的 Skill 自带默认 workflow、evaluator、policy 和输出格式。只给一个目标，它就会选用 `build_and_review`，并在开始前说明各项上限 |
| **中断后可恢复** | 每进入下一阶段前，状态都会写入 `.loopkit/runs/`。之后再开始时，LoopKit 会先问你要不要接着跑没完成的 run |
| **上限规则清楚** | 只保留一套 retry 上限。backtrack 之后次数继续累计；用完时停下来问你，而不是悄悄失败 |
| **输出更好读** | 每个决策一行进度。总结先说现在什么能用了；Human Gate 消息第一行就是问题，推荐选项排在最前 |
| **可路由 27 个 skill** | 新增 `find-skills`、`grilling`、`grill-me`、`grill-with-docs`、`improve-codebase-architecture`、`codebase-design`、`domain-modeling`，每个都分配到了路由角色。开跑前，LoopKit 会列出本次各阶段需要但你还没装的 skill，你同意才装 |

在同样的 13 个行为场景上，平均通过率从 66%（v4.1）提升到 95%（v4.2）。完整改动（含一项不兼容的 policy 变更）见 [CHANGELOG_v4_2.md](docs/changelog/CHANGELOG_v4_2.md)。

## LoopKit 的使用体验

你给 LoopKit 四类信息：

- **Goal：** 你要完成的变更或调查。
- **Evidence：** 能证明成功的命令、测试、review 或 artifact。
- **Limits：** retry 预算、范围边界，以及需要授权的动作。
- **Context：** Agent 应该使用的文件、规格、ticket 或产品约束。

LoopKit 会给 Agent 一个有纪律的继续方式：

- 执行当前 stage
- 收集 evidence
- 说明 decision
- 在 retry 前改变策略
- 需要人工决策时暂停
- 只有满足最终条件后才完成

## 为什么需要 LoopKit

大多数 Agent 设置只停留在能力选择：选中一个 Skill，执行一次，然后返回结果。

LoopKit 增加的是 Skill 执行之后的控制层：

```text
Goal
  |
  v
Workflow stage
  |
  v
Execute skill/tool
  |
  v
Collect evidence
  |
  v
Evaluate result
  |
  +--> pass --------> next stage
  +--> retry -------> same stage, changed strategy
  +--> backtrack ---> allowed upstream stage
  +--> human_gate --> pause for your decision
  +--> fail --------> stop with cause and fix
  +--> complete ----> finish the run
```

这种分离是有意设计的：

- **router** 决定应该执行哪个 Skill 或 workflow。
- **Loop Runtime** 决定执行之后发生什么。
- **evaluator** 在阶段前进之前检查真实证据。
- **policy layer** 限制 retries、backtracks、预算和高风险操作。

## 此仓库包含什么

此仓库以规范、文档、workflows、schemas、policies、验证脚本和可安装 Skill package 的形式发布 LoopKit。它不是后台 worker、托管服务或持久 daemon。

| Path | 用途 |
|---|---|
| `README.md` | 英文 README，也是多语言文档的 source of truth |
| `README.zh-CN.md` | 从 `README.md` 直接同步的简体中文 README |
| `assets/` | LoopKit 的 logo `logo.svg`，所有用到 logo 的地方都以它为唯一来源 |
| `docs/` | 面向开发者的设计说明、changelogs、路由说明、迁移说明和使用文档 |
| `registry/` | Skill 路由元数据、workflow registry、evaluator mappings 和输出规范 |
| `registry/external-skills/` | LoopKit 可路由到的上游 SkillsMP Skill 说明 |
| `runtime/` | Loop Runtime contract、schemas、policies、evaluator profiles 和 workflow template |
| `workflows/` | `build_and_review`、`prd_to_development`、launch readiness 等阶段计划 |
| `skills/loopkit/` | `npx skills add` 使用的可安装 LoopKit Skill source |
| `evals/loopkit/` | LoopKit Skill 的 behaviour evals 和 trigger evals |
| `scripts/` | 用于生成文件和 packaged Skill zips 的 build / validation scripts |
| `dist/` | 为 ChatGPT Project upload 准备的生成文件 |
| `ready-skills/` | ready-to-install layout 中的 packaged Skill zip |
| `uploadable-skills/` | upload workflows 使用的 packaged Skill zip |
| `validation/` | Checksums 和历史 validation summaries |

## 核心概念

### Decisions / 决策

每个 loop-enabled stage 都以且只以一个 decision 结束：

| Decision | 说明 |
|---|---|
| `pass` | 当前阶段满足 evaluator，可以进入下一阶段 |
| `retry` | 当前阶段失败，但预算仍允许再次尝试，且下一次会改变策略 |
| `backtrack` | 根因位于允许回退的上游阶段 |
| `human_gate` | 需要人工决策或授权 |
| `fail` | 当前 policy 下无法安全继续 |
| `complete` | 已满足最终验收条件 |

### Evidence / 证据

LoopKit 优先执行确定性的检查，再使用模型判断：

- dependency / install integrity
- lint
- typecheck
- tests
- production build
- schema 或 migration validation
- code review findings

除非检查真实运行过，或已经提供等价证据，否则不能声称检查已通过。

### Human Gates / 人工确认

LoopKit 会在不适合由机器独立决定的操作之前暂停，包括：

- 破坏性的文件系统或数据修改
- 生产环境部署
- 权限提升
- 对外发布或发送消息
- 重大范围或业务 policy 变化
- 重要的主观方向变化

## 快速开始

### 1. 安装 Skill

```bash
npx skills add loopkit-dev/loopkit
```

在本地工具链支持时，该安装命令会将 Skill 放到 `.agents/skills/`，并链接到各 Agent 自己的 Skill 目录。

安装后，目标项目中应该会出现类似这样的本地 Skill 入口：

```text
.agents/skills/loopkit/SKILL.md
```

### 2. 在 Codex 或其他 Agent 中使用

在 prompt 中点名 LoopKit，并给出目标、验收证据和限制：

```text
$loopkit Fix the failing tests in this repository.
Acceptance: python3 scripts/validate_project.py passes.
Limits: retry implementation at most 3 times.
```

更多 prompt 形态：

```text
$loopkit Implement the feature described in docs/spec.md.
Acceptance: tests and production build pass.
Review: run code review after implementation.
```

```text
$loopkit Improve this README.
Acceptance: generated dist README is updated and validation passes.
Do not change runtime behavior.
```

如果目标会修改代码且没有提供自定义 workflow，LoopKit 会使用默认的 `build_and_review` workflow：

```text
implementation -> review -> complete
```

### 3. 查看执行进度

LoopKit 用固定格式报告每个 stage decision：

```text
implementation  attempt 1  →  retry       2 tests failing, strategy changed: narrow parser fix
implementation  attempt 2  →  pass        validation command passed
review          attempt 1  →  pass        no blocking findings
                           →  complete
```

如果 run 被持久化，状态会存储在：

```text
.loopkit/runs/<run_id>/
```

该目录记录当前状态、events、evaluations 和 artifact metadata。你可以根据项目策略忽略或提交它。

## 更新 LoopKit

在当初安装的位置更新 Skill：

```bash
npx skills update loopkit        # 项目内安装，在项目目录里运行
npx skills update loopkit -g     # 全局安装
```

如果 `update` 显示没有可更新的内容，但你确定有新版本，就重新安装一次。这条命令会覆盖已安装的文件：

```bash
npx skills add loopkit-dev/loopkit
```

用 `npx skills list` 确认结果，并与 [`VERSION`](VERSION) 对照。

更新会保留什么、改变什么：

- **run 状态会保留。** `.loopkit/runs/` 属于你的项目，更新 Skill 不会动它；没完成的 run 更新后可以接着跑。
- **从 v4.1 升级：** v4.1 不保存 run 状态，所以没有需要迁移的内容。如果你的 workflow 从 `budget/v1` 读取 `max_stage_attempts` 或 `max_backtracks`，请改为从 `retry/v1` 读取 `stage_max_attempts` 和 `workflow_max_backtracks`。
- **被路由的 skill 要单独更新。** LoopKit 会路由到上游 skill，但不打包它们。开跑前，它会检查本次各阶段需要哪些 skill，只问一次，只装你同意的。已安装的用 `npx skills update` 更新，也可以提前装好：

| 路由角色 | 推荐 skill | 安装 |
|---|---|---|
| 动手前给方案挑毛病 | `grilling`（及 `/grill-me`、`/grill-with-docs`） | `npx skills add mattpocock/skills@grilling` |
| 架构与模块设计 | `codebase-design`、`domain-modeling`（及 `/improve-codebase-architecture`） | `npx skills add mattpocock/skills@codebase-design` |
| 找某个阶段缺的 skill | `find-skills` | `npx skills add vercel-labs/skills@find-skills` |

全部 27 个 skill、各自服务的路由角色和安装命令，见 [`registry/SKILL_REGISTRY.yaml`](registry/SKILL_REGISTRY.yaml) 的 `external_skills` 部分。

## 常见任务

| 任务 | 命令或 prompt |
|---|---|
| 安装 Skill | `npx skills add loopkit-dev/loopkit` |
| 更新 Skill | `npx skills update loopkit`（全局安装加 `-g`） |
| 验证这个仓库 | `python3 scripts/validate_project.py` |
| 重新生成派生文件 | `python3 scripts/build.py` |
| 只检查生成文件是否最新 | `python3 scripts/build.py --check` |
| 请求有边界的实现循环 | `$loopkit Implement <goal>. Acceptance: <check>. Limits: retry at most 3 times.` |
| 恢复未完成 run | `$loopkit Continue the unfinished run under .loopkit/runs/.` |

## 仓库工作流

项目根目录是 source of truth。修改源文件后，重新生成派生文件并验证 package：

```bash
python3 scripts/build.py
python3 scripts/validate_project.py
```

`scripts/build.py` 会重新生成：

- `skills/loopkit/references/`
- `dist/`
- packaged Skill zips
- `validation/SHA256SUMS.txt`

`scripts/validate_project.py` 会检查：

- 必需文件存在
- YAML 可以解析
- 发布的 Skill zips 包含必需文件
- 生成文件是最新的
- workflow 和 evaluator 引用可以解析
- runtime decisions 和 policies 保持一致

不要手动修改以下生成内容：

- `dist/`
- packaged Skill zips
- `skills/loopkit/references/`

请修改项目源文件，然后重新运行 build script。

### 源文件 vs 生成文件

| 如果你要修改... | 先改这里 | 然后运行 |
|---|---|---|
| 项目概览 | `README.md` 和 `README.zh-CN.md` | `python3 scripts/build.py` |
| ChatGPT Project instructions | `docs/CHATGPT_PROJECT_INSTRUCTIONS.md` | `python3 scripts/build.py` |
| Workflow 行为 | `workflows/*.md` | `python3 scripts/build.py` |
| Runtime policies 或 schemas | `runtime/` | `python3 scripts/build.py` |
| Skill routing metadata | `registry/` | `python3 scripts/build.py` |
| LoopKit logo | `assets/logo.svg` | `python3 scripts/build.py` |

## 已安装 Skill 的内容

从 `skills/loopkit/` 安装的 Skill 自带 Agent 在其他项目中运行控制循环所需的内容：

```text
skills/loopkit/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── default-workflow.md
    ├── evaluation-contract.md
    ├── evaluators.md
    ├── output-format.md
    ├── persistence.md
    ├── policies.md
    ├── runtime-model.md
    ├── state-machine.md
    └── workflow-schema.md
```

已安装的 Skill 是自包含的。除非你要编辑 LoopKit 本身，否则不需要完整仓库。

## Workflows

Loop enablement 是 opt-in。没有 `loop_enabled: true` 的 workflow 会保持普通顺序执行行为。

当前 workflow 文件：

- `workflows/build-and-review.md`
- `workflows/design-to-figma.md`
- `workflows/internet-product-development.md`
- `workflows/launch-readiness.md`
- `workflows/prd-to-development.md`
- `workflows/website-from-idea-to-code.md`

`build_and_review` 是主要的 loop-enabled workflow。它会执行实现、根据真实 build evidence 评估结果、review 结果，并在 review 发现 blocking issue 时 backtrack 到 implementation。

## ChatGPT Project 配置

使用 `dist/` 中生成的文件：

1. 将 `dist/01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md`
   复制到 ChatGPT Project Instructions。
2. 将 `dist/02_PROJECT_SOURCES_UPLOAD/` 中的文件上传到 Project Sources。
3. 将 `dist/03_CHATGPT_SKILLS_UPLOAD/` 中的每个 zip 上传到 ChatGPT Skills Library。
4. 当需要第三方 Skill 的精确行为时，单独安装对应的上游 SkillsMP Skill。

LoopKit 会索引并路由到上游 skills；它不会重新发布这些 skills 的完整 manuals。

## 开发说明

版本记录在 `VERSION`。

Changelog 文件：

- `docs/changelog/CHANGELOG_v3_6.md`
- `docs/changelog/CHANGELOG_v4_0.md`
- `docs/changelog/CHANGELOG_v4_1.md`
- `docs/changelog/CHANGELOG_v4_2.md`

当你修改 runtime rules 时，请在 `evals/loopkit/` 中新增或更新 eval scenarios。当你修改源文档或 workflow 文件时，请在发布前运行 build 和 validation commands。

## Troubleshooting / 故障排查

### `ModuleNotFoundError: No module named 'yaml'`

**原因：** `scripts/build.py` 和 `scripts/validate_project.py` 使用 PyYAML。

**解决：** 在你的 Python 环境中安装 PyYAML，然后重新运行验证：

```bash
python3 -m pip install PyYAML
python3 scripts/validate_project.py
```

### `build.py --check` 报告 stale files

**原因：** 源文件已修改，但派生文件还没有重新生成。

**解决：**

```bash
python3 scripts/build.py
python3 scripts/validate_project.py
```

### LoopKit run 暂停在 `human_gate`

**原因：** 请求的动作需要人工决策，例如生产环境、权限、破坏性操作或范围变更。

**解决：** 回答 Agent 给出的选项。run 可以从 `.loopkit/runs/<run_id>/` 继续。

### Skill 已安装，但找不到仓库 workflows

**原因：** 已安装的 Skill 是自包含的，只携带自己的 runtime references。完整仓库还包含 registry、workflow 和 distribution files。

**解决：** 编辑 LoopKit 本身时使用此仓库；只在其他项目中执行 bounded loop 时使用已安装的 Skill。

## 能力边界

LoopKit 定义 orchestration behaviour 和 control contracts。它本身不提供 autonomous background execution、crash recovery、scheduled workers、distributed execution 或 durable infrastructure。

这些能力需要真正的 host，例如 CI、worker service，或实现该 specification 的 agent harness。

## 致谢

`response_shape_convention` 借鉴了 ayghri 的
[i-have-adhd](https://github.com/ayghri/i-have-adhd) skill，许可为 MIT。LoopKit 将这些规则应用于 LoopKit run output，并将它们放在 `skills/loopkit/references/output-format.md`。

## License

[MIT](LICENSE)
