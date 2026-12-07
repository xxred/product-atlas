# OpenAgentRuntime 产品能力规格

本目录记录 [OpenAgentRuntime（OAR）](../../products/oar/product.md) 面向开发者及集成宿主提供的产品能力。范围仅限官方文档能够支持的用户可见行为，不描述内部架构、代码实现或部署方案。

OAR 是 Coding Agent Runtime 的统一控制与观察接口及 CLI，不是完整 Agent 工作台。宿主负责最终交互呈现、策略、存储、调度、通知和权限规则。各 Runtime 的能力并不完全一致，必须向用户呈现实际支持情况。

## Feature 目录

| ID | 能力 | 主要解决的问题 | 状态 |
|---|---|---|---|
| [F-018](F-018-runtime-installation-and-update.md) | Runtime 发现、安装与更新 | Runtime 是否可用、如何安装或更新 | captured |
| [F-019](F-019-runtime-account-access-and-usage.md) | Runtime 账户连接与用量查看 | 是否登录、账户使用情况如何 | captured |
| [F-020](F-020-runtime-model-discovery-and-selection.md) | Runtime 模型发现与执行选项选择 | 当前能运行哪些模型及哪些选项 | captured |
| [F-021](F-021-agent-session-interaction-and-control.md) | Agent 会话创建、续接与执行控制 | 如何启动、继续和干预会话 | captured |
| [F-022](F-022-execution-event-observation-and-attribution.md) | Agent 执行事件观察与归属呈现 | 发生了什么、哪个 Agent 执行 | captured |
| [F-023](F-023-runtime-capability-inventory.md) | Runtime 能力清单发现 | 当前目录配置了哪些能力 | captured |
| [F-024](F-024-runtime-agent-setup-forms.md) | Runtime Agent 配置表单 | 如何呈现 Runtime 特有配置项 | captured（有限交付） |
| [F-025](F-025-host-provided-agent-tools.md) | 宿主工具向 Agent 开放 | Agent 如何使用宿主提供的能力 | captured |

## 与通用 Feature 的关系

OAR 的具体能力与通用 Agent 交互能力互相关联，但不重复定义：

- [F-012 Agent 任务管理](../agent-integration/F-012-task-management.md)：描述任务目标及其业务状态；OAR 会话不等同于通用任务。
- [F-013 Agent 任务执行过程与记录](../agent-integration/F-013-run-execution-history.md)：描述每轮执行与历史；F-022 补充 OAR 的事件观察和归属事实。
- [F-014 Agent 身份、职责与可用状态](../agent-integration/F-014-agent-identity-and-status.md)：描述用户可理解的 Agent 身份；OAR 的事件归属可为其提供信息，但不是 Agent roster 管理。
- [F-015 Agent 任务委托与协作](../agent-integration/F-015-agent-delegation.md)：描述一般委托和协作；OAR 子 Agent 能力是其一个有来源的产品实例。
- [F-016 Agent 任务进度与结果汇报](../agent-integration/F-016-agent-progress-and-result-reporting.md)：OAR 事件可作为宿主生成反馈的依据，但 OAR 不提供通用通知服务。
- [F-017 Agent 任务进度保留与续办](../agent-integration/F-017-task-checkpoint-and-resumption.md)：OAR 可恢复 Runtime 原生会话，不等于通用业务任务检查点。

## 已确认与未确认的范围

**官方文档已明确描述：** Runtime 安装/更新、账户访问与用量、模型发现、会话控制和恢复、事件记录与归属、能力清单、部分配置表单、宿主工具接入及子 Agent 委托。

**需要保持限制表达：** 配置表单仅部分交付；库存查询、账户用量和会话控制按 Runtime 有不同支持情况；Agent 归属信息有精度差异；子 Agent 的权限边界需由宿主明确。

**本次不作为 OAR 已有能力记录：** 完整图形化 Agent 工作台、Agent 创建/删除/生命周期管理、通用业务任务调度与队列、跨会话长期记忆管理、统一推送通知、自动化审批策略、通用检查点回滚。这些未从官方资料中确认。

## 产品观察

- [产品身份与覆盖范围](../../observations/2026/2026-12-07-oar-identity.md)
- [Runtime 安装、账户与模型](../../observations/2026/2026-12-07-oar-runtime-setup.md)
- [会话、控制与执行事件](../../observations/2026/2026-12-07-oar-session-records.md)
- [能力清单、配置与扩展](../../observations/2026/2026-12-07-oar-extensions.md)

## 可复用交互模式

本次不新增 Pattern。执行事件驱动的进度反馈、主责与协作 Agent 关系、任务中断续办可分别关联既有 [PAT-006](../../patterns/PAT-006-event-driven-task-reporting.md)、[PAT-007](../../patterns/PAT-007-primary-agent-delegation.md) 和 [PAT-008](../../patterns/PAT-008-checkpointed-failure-recovery.md)。单一产品观察不足以证明新的跨产品通用规律。

## 证据状态

上述 Feature 使用 `status: captured`，成熟度为 `initial`。证据来自 2026-12-07 查阅的官方仓库与官方规范，未在本次研究中对所有 Runtime 做真实账户登录、会话执行和功能覆盖测试。不可将 captured 解读为所有 Runtime 均已实测支持。
