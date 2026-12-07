---
id: F-021
title: Agent 会话创建、续接与执行控制
status: captured
maturity: initial
category: agent-runtime
---

# F-021 Agent 会话创建、续接与执行控制

## 用户价值

开发者可以用一致的使用方式启动不同 Coding Agent Runtime 的会话、继续既有对话，并在执行过程中发送新指令或请求中止；同时清楚知道 Runtime 是否接受了操作以及任务最终发生了什么。

## 问题

不同 Runtime 的交互控制并不一致。若把“控制请求已接受”当作“执行已完成”，或将会话释放当作“底层任务已停止”，宿主就会向用户提供错误状态。多会话并行时，用户还必须知道输入进入了哪一个会话。

## 角色与前置条件

- **角色**：开发者、Agent 工作区用户。
- **前置条件**：Runtime 已安装且可用；账户和模型条件满足；用户已选择目标会话或创建新会话。
- 恢复会话需要用户或宿主持有先前 Runtime 原生会话标识；历史列表和保存责任由宿主承担。

## 主流程

1. 用户选择 Runtime、工作目录和可选模型，创建新会话；或从宿主保存的会话记录中选择一项继续。
2. 系统显示会话打开结果；成功后用户可以发送任务输入。
3. 会话执行期间，用户可查询当前状态，并在 Runtime 支持时追加即时指令、排队输入或撤回尚未执行的输入。
4. 用户可在必要时请求中止当前执行；系统展示控制请求是否被接受，并继续等待 Runtime 对执行结果的事实反馈。
5. 当 Runtime 报告本轮执行结束时，系统展示结果；用户可以继续在同一会话发起下一轮输入。
6. 用户结束当前交互后可以释放会话控制；释放后不应声称 Runtime 的底层工作一定已停止。

## 状态变化

| 状态 | 含义 |
|---|---|
| not-open | 尚未创建或恢复会话 |
| opening | 正在打开新会话或恢复原生会话 |
| open-failed | 会话未能打开 |
| idle | 会话已打开，当前没有活动执行 |
| running | Runtime 正在处理当前轮输入 |
| waiting | Runtime 正在等待输入、用户确认或其他执行结果 |
| control-pending | 用户发出的控制请求尚未得到接受/拒绝结果 |
| turn-ended | Runtime 已明确报告本轮执行结束 |
| released | OAR 已释放对会话的控制；底层工作是否停止不能仅凭此状态判断 |
| exited | Runtime 会话对应的执行已退出 |

状态流转：not-open → opening → idle / open-failed；idle → running（用户发送输入）；running → waiting / turn-ended；running / waiting → control-pending → running / waiting / turn-ended；用户释放会话后进入 released；Runtime 报告执行退出后进入 exited。新一轮输入可使 turn-ended 返回 running。released 和 exited 不应混为一谈。

## 边界与异常

- 会话恢复是重新打开 Runtime 原生对话，不是恢复任意业务任务的通用检查点；详见通用 [F-017](../agent-integration/F-017-task-checkpoint-and-resumption.md) 的独立能力边界。
- Prompt、queue、abort 等能力在适配器间有差异；steer、withdraw 等并非所有 Runtime 都支持。
- 不支持的操作应表现为不可用或明确拒绝，不可伪装成已执行。
- 控制请求得到 accepted，只表示 Runtime 接受该控制请求；后续仍需观察实际执行结果。
- 会话 released 不代表本轮 turn 已结束，也不代表运行中的本地工作一定停止。
- OAR 没有由本 Feature 证明的通用定时任务、暂停队列、跨任务调度或业务任务管理能力。

## 验收标准

- 用户能够创建新会话并在成功后发送输入。
- 用户能够在宿主持有有效会话标识时继续 Runtime 原生会话。
- 每条输入和控制操作都能明确关联到目标会话。
- 不支持的控制操作会显示为不可用或明确拒绝。
- 控制请求接受与任务实际结束有不同反馈。
- 用户能区分本轮结束、会话释放和执行退出。
- 宿主没有保存历史信息时，不会假称 OAR 提供了可检索的长期会话列表。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-03](../../observations/2026/2026-12-07-oar-session-records.md)。
- 官方来源：[Conversation](https://github.com/botiverse/oar/blob/main/docs/spec/conversation.md)、[Record stream](https://github.com/botiverse/oar/blob/main/docs/spec/record-stream.md)、[Session graph and cursor](https://github.com/botiverse/oar/blob/main/docs/spec/session-graph-and-cursor.md)。
- 与 [F-013 执行过程与记录](../agent-integration/F-013-run-execution-history.md)、[F-017 进度保留与续办](../agent-integration/F-017-task-checkpoint-and-resumption.md) 关联。
