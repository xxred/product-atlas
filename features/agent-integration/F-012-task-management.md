---
id: F-012
title: Agent 任务管理
status: captured
maturity: proposal
category: agent-integration
---

# F-012 Agent 任务管理（Task）

## 用户价值
用户可以通过消息渠道创建任务，并清楚地区分新任务、后续任务、连续步骤和取消/修改请求；多个任务同时存在时仍能识别各自目标与进度。

## 功能范围
- 接收用户通过消息发送的任务目标，并明确反馈已接收的任务。
- 为每项任务提供可识别的名称、目标、发起人、当前状态和最近进展。
- 支持查看当前任务、历史任务和仍需处理的任务。
- 支持对任务补充要求、修改范围、暂停、继续和取消。
- 支持创建独立任务，以及表达“完成 A 后再做 B”的有序任务关系。
- 明确区分对当前任务的追问与用户新下达的独立任务。

## 任务关系
| 用户表达 | 功能行为 |
|---|---|
| “刚才的结果再补充说明” | 作为当前任务的补充 |
| “基于这个结果继续做” | 作为当前任务的后续工作 |
| “先完成 A，再做 B” | 将 B 作为 A 之后的任务 |
| “另外再做 C” | 创建独立任务 |
| “取消刚才那项” | 取消被明确指向的任务 |
| 指向不明确 | 请求用户指出目标任务 |

## 任务状态
| 状态 | 含义 |
|---|---|
| queued | 已接收，等待开始 |
| running | 正在执行 |
| waiting-for-user | 等待用户补充信息 |
| waiting-for-approval | 等待用户确认或授权 |
| waiting-for-delegation | 正在等待受托 Agent 完成工作 |
| blocked | 暂时无法继续 |
| partially-completed | 已完成部分目标，仍有未完成事项 |
| completed | 目标已完成 |
| failed | 未能完成目标 |
| cancelled | 已取消 |

## 状态流转
- queued → running / cancelled
- running → waiting-for-user / waiting-for-approval / waiting-for-delegation / blocked / partially-completed / completed / failed / cancelled
- waiting-for-user → running / cancelled
- waiting-for-approval → running / cancelled
- waiting-for-delegation → running / blocked / partially-completed / failed / cancelled
- blocked → running / failed / cancelled
- partially-completed → running / completed / failed / cancelled
- completed、failed、cancelled 为本次任务的结束状态；后续新工作应作为后续任务或新任务表达。

## 验收标准
- 用户能确认系统接收的是哪一项任务。
- 同一会话存在多个任务时，每项任务的目标和状态均可区分。
- 用户追问、追加步骤和独立新任务不会被混淆。
- 用户可以查询指定任务当前状态和最终结果。
- 任务等待用户、等待确认、受阻、部分完成或结束时有明确说明。
- 未经用户明确授权，不会因任务完成而自动启动一个无关的新任务。

## 说明
这是待评审的功能提案，不表示某个具体消息平台或 Agent 产品已经提供全部能力。
