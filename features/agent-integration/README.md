# Agent 接入与任务协作功能

本目录整理通过消息渠道向 Agent 委托任务的产品能力与交互模式。各项规格描述用户可见的功能，不描述后台架构或技术实现。

| ID | 核心概念 | 功能规格 | 状态 |
|---|---|---|---|
| F-011 | 消息渠道任务交互 | [总览](F-011-messaging-agent-task-orchestration.md) | captured / proposal |
| F-012 | Task | [Agent 任务管理](F-012-task-management.md) | captured / proposal |
| F-013 | Run | [Agent 任务执行过程与记录](F-013-run-execution-history.md) | captured / proposal |
| F-014 | Agent | [Agent 身份、职责与可用状态](F-014-agent-identity-and-status.md) | captured / proposal |
| F-015 | Delegation | [Agent 任务委托与协作](F-015-agent-delegation.md) | captured / proposal |
| F-016 | Report | [Agent 任务进度与结果汇报](F-016-agent-progress-and-result-reporting.md) | captured / proposal |
| F-017 | Checkpoint | [Agent 任务进度保留与续办](F-017-task-checkpoint-and-resumption.md) | captured / proposal |

## 六个功能概念的边界
- **Task** 表达用户要完成的目标，以及任务之间的先后和关联。
- **Run** 表达某一任务的一轮执行过程及其结果。
- **Agent** 表达承担工作的执行者、职责和可用状态。
- **Delegation** 表达任务中的工作如何交由其他 Agent 协作完成。
- **Report** 表达任务在什么时机、以什么内容向用户反馈。
- **Checkpoint** 表达任务中断前的进度，以及用户如何决定后续处理。

以上是产品功能层的概念划分，不要求与软件内部对象或模块一一对应。
