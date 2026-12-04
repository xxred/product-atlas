---
id: F-015
title: Agent 任务委托与协作
status: captured
maturity: proposal
category: agent-integration
---

# F-015 Agent 任务委托与协作（Delegation）

## 用户价值
用户能够了解主 Agent 将哪些工作交给其他 Agent、为什么委托、当前进展如何，以及受托结果是否已经被主任务采纳。

## 功能范围
- 主 Agent 可以将一个目标明确的子任务委托给其他 Agent。
- 委托内容应让用户看得懂，包括要完成的工作、预期结果和完成条件。
- 用户可以查看委托对象、委托原因、当前状态和返回结果。
- 一个任务可以包含多个委托工作；用户能够区分各项委托及其对总体任务的影响。
- 受托 Agent 返回结果后，主 Agent 对结果进行确认，再向用户汇总。
- 用户可以了解委托被拒绝、失败、超时或取消的情况。
- 必要时可以改由主 Agent 继续处理，或将未完成部分交由其他 Agent。

## 委托状态
| 状态 | 含义 |
|---|---|
| proposed | 已提出委托，尚未确认接手 |
| accepted | 已接受委托，尚未开始 |
| running | 正在处理 |
| waiting | 等待补充信息或外部条件 |
| completed | 已完成并返回结果 |
| partially-completed | 仅完成部分目标 |
| failed | 未能完成 |
| declined | 未接受委托 |
| timed-out | 超过约定时间仍未完成 |
| cancelled | 委托已取消 |

## 状态流转
- proposed → accepted / declined / cancelled
- accepted → running / cancelled / timed-out
- running → waiting / completed / partially-completed / failed / cancelled / timed-out
- waiting → running / failed / cancelled / timed-out
- partially-completed → running / completed / failed / cancelled
- completed、failed、declined、timed-out、cancelled 为该次委托的结束状态。

## 验收标准
- 用户能识别一项委托的目标、受托 Agent 和当前状态。
- 委托完成与否能够反映在主任务的进度中。
- 受托结果不会未经确认就被描述为整个主任务的最终结果。
- 委托失败或未完成时，用户能理解对主任务的影响。
- 用户能区分主 Agent 直接执行与委托其他 Agent 执行的工作。

## 说明
这是待评审的功能提案。委托是用户可感知的任务协作行为，不限定 Agent 之间采用何种技术方式协作。
