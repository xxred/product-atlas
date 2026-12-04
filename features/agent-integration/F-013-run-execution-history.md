---
id: F-013
title: Agent 任务执行过程与记录
status: captured
maturity: proposal
category: agent-integration
---

# F-013 Agent 任务执行过程与记录（Run）

## 用户价值
用户能够理解一项任务当前执行到哪里、经历过哪些执行过程，以及失败后是否发生过再次执行。

## 功能范围
- 在任务详情中呈现当前执行过程及其阶段。
- 显示执行开始、阶段进展、暂停、恢复和结束等用户可理解的信息。
- 区分一项任务与该任务的每一轮执行：任务目标保持连续，每轮执行有独立结果。
- 保留以往执行结果，用户可以了解上一次执行为何停止，以及本次执行与上次有何不同。
- 对执行中的等待、超时、中断和失败给出明确状态。
- 展示与执行过程相关的用户可访问产物和结果。

## 执行过程状态
| 状态 | 含义 |
|---|---|
| not-started | 尚未开始 |
| running | 正在执行 |
| waiting | 等待输入、确认或其他工作结果 |
| paused | 暂停，后续可以继续 |
| completed | 本轮执行正常结束 |
| failed | 本轮执行未能完成 |
| interrupted | 本轮执行被中断 |
| timed-out | 本轮执行超过允许等待时间 |

## 状态流转
- not-started → running
- running → waiting / paused / completed / failed / interrupted / timed-out
- waiting → running / paused / failed / interrupted / timed-out
- paused → running / interrupted
- completed、failed、interrupted、timed-out 为本轮执行的结束状态。
- 任务再次执行时应呈现为新一轮执行，不能让用户误以为上一轮从未失败或中断。

## 验收标准
- 用户可以区分任务总体状态和当前/历史执行过程状态。
- 用户可以查看本轮执行的阶段和最近进展。
- 执行失败、中断或超时时，用户可以识别本轮执行的结束原因。
- 再次执行后，历史执行结果仍可查看。
- 执行过程展示的是用户可理解的阶段、活动和结果，不要求展示模型隐藏思维过程。

## 说明
这是待评审的功能提案。Run 在这里是用户可理解的一轮任务执行，不限定内部如何组织或保存执行记录。
