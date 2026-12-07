---
id: F-025
title: 宿主工具向 Agent 开放
status: captured
maturity: initial
category: agent-runtime
---

# F-025 宿主工具向 Agent 开放

## 用户价值

开发者可以把宿主应用已有的业务或工作区能力开放给 Coding Agent，使 Agent 在完成任务时能够调用宿主允许使用的工具，而不必让用户离开当前工作区手工搬运信息。

## 问题

Agent Runtime 自带的工具未必了解宿主应用的业务数据和操作能力。若宿主无法安全、明确地提供自己的工具，Agent 就难以完成跨越工作区边界的任务；若工具调用缺少清楚反馈，用户又无法判断 Agent 做了什么。

## 角色与前置条件

- **角色**：宿主应用开发者、工作区管理员、使用 Agent 的用户。
- **前置条件**：宿主已定义要提供给 Agent 的工具，并确认其可用范围和权限规则；所选 Runtime 支持相应工具接入方式。
- 工具授权与用户审批规则由宿主产品明确，不应推定 OAR 自动替宿主完成权限管理。

## 主流程

1. 宿主应用选择向某个 Runtime 会话开放的工具能力。
2. 用户查看当前工作区可供 Agent 使用的工具范围（若宿主提供该视图）。
3. 用户发起任务后，Agent 在任务过程中按需调用可用工具。
4. 宿主从执行活动中识别工具调用、进展和返回结果，并向用户提供可理解的反馈。
5. 工具调用成功后，Agent 可以继续完成当前任务；调用失败或权限不足时，宿主反馈失败原因或需要用户介入的事项。
6. 宿主或用户调整工具范围后，后续可用能力按实际更新情况显示。

## 状态变化

| 状态 | 含义 |
|---|---|
| not-configured | 宿主尚未向该会话提供工具 |
| available | 所选会话已具备可使用的宿主工具 |
| invoked | Agent 已发起工具调用 |
| running | 工具调用正在处理 |
| succeeded | 工具已返回成功结果 |
| failed | 工具调用未成功 |
| unavailable | 当前 Runtime 不支持所需的工具接入或工具不可用 |

主要流转：not-configured → available → invoked → running → succeeded / failed；当 Runtime 不支持或宿主撤销能力时，当前状态为 unavailable。工具调用的完成不等于 Agent 的整体任务完成，整体任务状态仍由通用任务规格 [F-012](../agent-integration/F-012-task-management.md) 描述。

## 边界与异常

- OAR 提供宿主工具接入能力，但不因此提供统一业务权限、审批或审计工作台。
- 工具说明中的权限提示不能等同于强制执行的授权策略；宿主必须明确工具能做什么、谁能调用及何时需要用户批准。
- 不同 Runtime 对工具接入和会话中工具列表变更的支持可能不同。
- 宿主工具清单与 [F-023 Runtime 能力清单](F-023-runtime-capability-inventory.md) 的方向不同：F-023 查询 Runtime 已配置能力；本 Feature 是宿主向 Agent 开放能力。
- 工具调用状态应与 Agent 整体任务状态区分。
- 不要把 MCP Server 配置存在误显示为工具已成功连接或调用。

## 验收标准

- 宿主能够明确选择要向 Agent 开放的工具范围。
- 用户能知道当前会话是否可使用宿主工具（当宿主提供该反馈时）。
- 工具调用、执行中、成功和失败有可区分的反馈。
- 工具接入不绕过宿主声明的授权和审批规则。
- Runtime 不支持某种接入方式时，宿主明确提示而不是静默忽略。
- 工具调用成功不会导致整体任务被误标为完成。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-04](../../observations/2026/2026-12-07-oar-extensions.md)。
- 官方来源：[OAR README — host tools](https://github.com/botiverse/oar/blob/main/README.md)、[Runtime matrix — host-served tools](https://github.com/botiverse/oar/blob/main/docs/spec/runtime-matrix.md)。
- 授权与审批是宿主产品责任；本 Feature 不声称 OAR 提供统一授权中心。
