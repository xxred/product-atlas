---
id: F-014
title: Agent 身份、职责与可用状态
status: captured
maturity: proposal
category: agent-integration
---

# F-014 Agent 身份、职责与可用状态（Agent）

## 用户价值
当任务由不同 Agent 负责或协作时，用户知道当前是谁在处理、各自擅长什么、承担什么责任，以及是否能够继续接收工作。

## 功能范围
- 展示参与任务的 Agent 身份或角色名称。
- 展示 Agent 的职责、能力范围和适用任务类型。
- 明确区分主要负责当前任务的 Agent 与协助处理局部工作的 Agent。
- 用户可以理解某项工作为什么交给当前 Agent 处理。
- 展示 Agent 当前是否可用、正在处理工作或暂不可用。
- 当负责 Agent 发生变化时，向用户说明责任交接。

## Agent 可用状态
| 状态 | 含义 |
|---|---|
| available | 可接受新任务 |
| working | 正在处理任务 |
| unavailable | 当前不可接受任务 |
| attention-required | 需要处理阻塞或等待事项 |

## 状态流转
- available → working / unavailable
- working → available / attention-required / unavailable
- attention-required → working / available / unavailable
- unavailable → available

状态反映 Agent 对用户可见的工作可用性，不等同于模型、进程或服务的技术运行状态。

## 验收标准
- 用户能识别当前任务的主要负责 Agent。
- 用户能查看参与协作的 Agent 及其职责。
- 用户能分辨 Agent 忙碌、不可用和需要关注的状态。
- 任务责任发生交接时，用户能看出交接前后的负责人。
- 不会把某个 Agent 的局部完成误报为整个任务完成。

## 说明
这是待评审的功能提案。Agent 的身份与可用状态按用户可见能力描述，不规定 Agent 的内部构成或运行方式。
