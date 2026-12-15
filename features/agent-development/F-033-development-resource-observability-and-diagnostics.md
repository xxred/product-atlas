---
id: F-033
title: 开发资源观测与故障诊断
status: captured
maturity: proposal
category: agent-development
---

# F-033 开发资源观测与故障诊断

## 用户价值

用户能够快速判断多个 Agent 的开发环境是否健康、资源被什么占用、服务为什么启动失败，以及哪些资源可以安全清理，而不必逐个询问 Agent 或手动排查宿主机。

## 问题

多工作区并行开发会增加磁盘、内存、进程、服务和缓存的总量。平台如果只记录任务成功或失败，用户仍无法判断是依赖下载、构建、环境准备、服务启动、端口冲突还是资源耗尽导致问题。

## 角色与前置条件

- **角色**：开发者、项目负责人、环境管理员、执行 Agent。
- **前置条件**：用户有权查看对应项目或工作区的运行状态；具体资源指标取决于执行环境实际支持情况。

## 主流程

1. 用户打开项目环境概览，查看活动工作区、Run、服务、缓存和待清理资源。
2. 用户选择某个工作区或 Run，查看其环境状态、最近活动、资源占用和错误记录。
3. 发生失败时，系统按用户能理解的类别展示问题，例如环境准备失败、依赖还原失败、构建失败、服务未就绪、端口被占用、环境不可达或资源不足。
4. 对端口冲突，系统展示目标服务、端口、所属工作区和可识别的占用来源；若无法确定来源，应明确显示“占用来源未知”。
5. 系统提供安全的后续动作，例如查看服务日志、停止本工作区服务、释放空闲环境、重新准备或改选环境；可能影响其他任务的操作必须说明影响范围。
6. 用户完成处理后，可以查看问题是否解除及对应服务或任务是否恢复。

## 可见信息

| 信息类别 | 可见内容 |
|---|---|
| 工作区 | 名称、项目、分支、使用者、状态、最近活动 |
| 执行环境 | 环境类型、适用平台、运行状态、健康情况 |
| 服务 | 名称、端口、访问地址、启动状态、最近错误 |
| 缓存与产物 | 类型、占用量、可否清理、最近使用情况 |
| 资源 | 磁盘、内存、CPU、活动进程或其他实际可获得指标 |
| 事件记录 | 初始化、启动、停止、恢复、清理、失败及其结果 |

## 状态变化

诊断结果：healthy、warning、blocked、failed、unknown。资源或服务恢复后，系统应刷新状态并保留最近一次问题记录。指标暂不可获取时显示 unknown，不得把缺失数据显示为 0 或健康。

## 边界与异常

- 用户只能看到其权限范围内的工作区、进程、日志和资源信息。
- 原生执行环境可能只能识别部分进程或端口占用来源；不能确认时应如实呈现未知。
- 资源指标缺失不等于资源占用为零。
- 对其他工作区或系统级进程执行停止、清理等动作前，必须提示受影响对象并要求相应权限。
- 缓存清理前要显示其作用范围，以及可能造成的重新下载或重新构建。
- 日志可能包含路径、环境变量或敏感信息，展示时应遵守既有凭据和隐私规则。

## 验收标准

- 用户可以从项目概览定位到占用资源或失败的具体工作区。
- 服务启动失败时，错误类型、目标端口和可识别的占用来源可见。
- 无法识别的指标或来源显示 unknown，而不是伪造正常状态。
- 用户可以查看环境准备、构建、服务启动和清理过程的关键记录。
- 清理或停止操作会说明目标及影响范围。
- 资源或服务恢复后，系统能够显示恢复状态并保留问题记录。
- 用户无法查看或操作无权访问的其他工作区和进程。

## 证据与说明

- LoopForge：执行准备步骤、预览服务状态、Runner 活动和工作区回收均保留可观察状态。[Workspace preparation](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/workspace_preparation.go)、[Workspace preview service](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/workspace_preview_service.go)。
- Coder：工作区状态区分 Running、Stopped、Failed、Unhealthy 等状态。[Workspace lifecycle](https://coder.com/docs/workspaces/workspace-lifecycle)。
- GitHub Codespaces：转发端口有列表、标签和访问可见性。[Forwarding ports](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)。
- 本 Feature 只要求呈现执行环境实际可获得的信息，不要求所有环境暴露完全相同的系统指标。

## 相关功能

- [F-027 隔离执行环境](F-027-isolated-execution-environments.md)
- [F-030 依赖与构建缓存复用](F-030-dependency-and-build-cache-reuse.md)
- [F-031 开发服务管理与预览访问](F-031-development-service-management-and-preview.md)
- [F-032 开发环境生命周期与恢复](F-032-development-environment-lifecycle.md)
