---
id: OBS-20261207-OAR-03
product: oar
observed_at: 2026-12-07
status: captured
verification: official-docs-reviewed
source_url: https://github.com/botiverse/oar/blob/main/docs/spec/record-stream.md
---

# OpenAgentRuntime — 会话、控制与执行事件

## 来源支持的事实

- OAR 提供 Runtime 会话创建和原生会话恢复能力。恢复操作以先前会话的 Runtime 原生会话标识为依据。
- 会话接受新输入，并在 Runtime 支持时允许对正在执行的任务追加指令、排队输入、撤回待处理输入或中止执行。
- 官方规范将控制操作的接受/拒绝结果与 Runtime 随后产生的执行事实区分。控制操作被接受不代表任务已经完成或中止。
- 会话执行期间产生有序事件记录；记录可包含消息、工具活动、阶段变化、用量以及 Runtime 报告的 Agent 归属。
- 事件带有会话和 Agent 路径等归属信息，使宿主能够区分主 Agent 与子 Agent 的活动。
- OAR 提供供宿主读取事件的观察能力；CLI 也提供运行进度展示和记录输出入口。
- OAR 的会话释放仅表示 OAR 不再控制该会话；官方文档明确说明这不等于 Runtime 原生任务一定已经停止。
- 宿主可以保存记录并决定如何呈现历史；不能将会话流本身描述成 OAR 自带的长期历史工作台。

## 观察步骤与环境

- 观察日期：2026-12-07。
- 查阅官方会话输入规范、record-stream 规范、会话图与游标规范及 CLI 文档。
- 未通过真实 Runtime 验证每种控制行为。

## 可见行为

集成应用可以让用户看到会话是否已打开、输入是否被接受、当前执行阶段、工具活动、Agent 归属及 Runtime 返回的结束结果。对不支持某项操作的 Runtime，应用应清楚显示不可用。

恢复会话后，用户继续的是 Runtime 原生对话；新的观察流重新开始。若要保留跨进程或跨时间的历史，宿主产品必须负责保存和展示记录。

## 与既有观察的差异

- 与 F-013 的关系：OAR 为执行过程提供可观察事件和记录；F-013 仍是通用的执行过程与历史能力抽象。
- 与 F-016 的关系：事件可以作为宿主生成进度和结果反馈的依据，但 OAR 不提供统一通知服务。
- 与 F-017 的关系：原生会话恢复可以延续对话，不等同于通用业务任务检查点、任意节点回滚或重复工作判定。

## 局限与待验证项

- 控制能力按 Runtime 声明；不能假定所有 Runtime 都支持 steer、withdraw 或相同的中止语义。
- 需要区分控制请求已接受、Runtime 已报告结束、会话已释放和底层进程退出。
- 不得将事件内容等同于模型隐藏思维过程；产品只应呈现适合用户查看的活动、阶段、摘要和结果。
- 是否能恢复、何时能恢复以及恢复后支持哪些选项，取决于具体 Runtime 和版本。
- 本次没有真实运行时会话记录作为实测附件。

## 来源

- [Conversation input and control](https://github.com/botiverse/oar/blob/main/docs/spec/conversation.md)
- [Record stream](https://github.com/botiverse/oar/blob/main/docs/spec/record-stream.md)
- [Session graph and cursor](https://github.com/botiverse/oar/blob/main/docs/spec/session-graph-and-cursor.md)
- [Runtime matrix](https://github.com/botiverse/oar/blob/main/docs/spec/runtime-matrix.md)
- [CLI run and record](https://github.com/botiverse/oar/blob/main/packages/cli/README.md)
