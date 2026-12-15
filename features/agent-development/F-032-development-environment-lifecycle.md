---
id: F-032
title: 开发环境生命周期与恢复
status: captured
maturity: proposal
category: agent-development
---

# F-032 开发环境生命周期与恢复

## 用户价值

用户可以按任务进度保留或释放开发环境资源。暂时不工作时可以停止环境以释放运行资源；之后仍可恢复工作区继续开发；确定不再需要时再彻底销毁，避免失败任务和历史环境长期占用磁盘。

## 问题

开发工作区、执行容器、运行进程、依赖缓存和构建结果的生命周期并不相同。若“停止”就删除全部内容，用户会丢失工作进度；若只停止 Agent 而保留所有运行资源，又会持续占用内存、磁盘和端口。

## 角色与前置条件

- **角色**：开发者、任务负责人、环境管理员。
- **前置条件**：当前任务或工作区已创建；用户具有对应环境的控制权限。
- 系统能够显示工作区和执行环境的关联状态。

## 主流程

1. 用户查看项目下正在使用、空闲、已停止、可恢复和待清理的环境。
2. 用户可以停止当前环境；系统说明将释放哪些运行资源，以及哪些工作区、修改和缓存会保留。
3. 用户再次打开工作区时，可以恢复原有环境或按当前模板重新准备，并看到恢复进度。
4. 用户可以创建检查点或归档工作区，以保留任务阶段的代码和必要资料。
5. 用户可以设置闲置自动停止、保留期限和清理策略；自动动作执行前后均提供可见反馈。
6. 用户确定不再需要环境时，可以选择销毁；系统列明将删除的工作区、运行资源和专属缓存，并提示无法恢复的内容。
7. 任务失败、取消或平台异常退出时，系统能够识别遗留环境，并给出恢复、保留或清理入口。

## 生命周期状态

| 状态 | 含义 |
|---|---|
| creating | 正在创建 |
| preparing | 正在初始化 |
| ready | 已就绪 |
| running | 有任务或服务正在运行 |
| idle | 暂无活动，但资源仍保留 |
| stopping | 正在停止运行资源 |
| stopped | 运行资源已停止，保留内容可恢复 |
| checkpointed | 已保存可恢复的工作状态 |
| restoring | 正在恢复 |
| archived | 已归档，通常不再占用活动运行资源 |
| failed | 创建、准备、停止或恢复失败 |
| deleting | 正在销毁 |
| deleted | 已销毁 |

## 用户操作及影响

| 操作 | 保留内容 | 释放内容 |
|---|---|---|
| Stop | 工作区和明确标记为保留的缓存 | 正在运行的服务和执行资源 |
| Checkpoint | 可恢复的工作区内容和任务关联信息 | 可选释放活动执行资源 |
| Restore | 恢复已保留的工作区内容 | 不应擅自恢复已过期或不兼容的运行服务 |
| Archive | 归档的工作区及交付记录 | 活动运行资源 |
| Destroy | 用户明确选择保留的独立交付产物 | 工作区、专属运行资源及选定的专属缓存 |

## 边界与异常

- 停止、检查点、归档和销毁是不同操作，不得用一个“清理”按钮隐含执行全部动作。
- 缓存是否保留应独立于工作区是否保留；共享缓存仍被其他任务使用时，不得随单个工作区销毁而删除。
- 恢复时若模板、工具链或依赖环境已经变化，应提示需要重新准备的部分。
- 已完成的服务可能无法在恢复后自动继续运行；用户应看到哪些服务需要重新启动。
- 正在运行或有其他用户使用的环境，销毁前应展示占用者、未完成工作和潜在数据损失。
- 自动回收失败时应保留失败状态和重试入口，而不是从列表中静默消失。

## 验收标准

- 用户可以明确区分停止、保留、检查点、归档和销毁。
- 停止环境后运行资源被释放，工作区内容按用户选择保留。
- 用户能够恢复已停止或已保存的工作区，并看到恢复结果。
- 用户能够按闲置时间和保留策略管理环境生命周期。
- 销毁操作会展示受影响资源及不可恢复内容。
- 共享缓存不会因某个工作区被删除而被误删。
- 自动回收和异常恢复均有状态、结果及失败原因。

## 证据与说明

- Coder：工作区停止时，持久资源保留而临时资源可被销毁；删除时才销毁全部资源。工作区有 Running、Stopped、Deleted 及 Failed、Unhealthy 等状态。[Workspace lifecycle](https://coder.com/docs/workspaces/workspace-lifecycle)。
- DevPod：闲置自动停止可保留机器数据和状态，重新启动后继续使用。[Inactivity timeout](https://devpod.sh/docs/developing-in-workspaces/inactivity-timeout)。
- LoopForge：区分保留工作区、回收容器、回收依赖缓存和彻底清理工作区。[Sandbox manager](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_manager.go)、[Workspace cleanup](https://github.com/Tencent/LoopForge/blob/main/internal/engine/workspace_cleanup.go)。

## 相关功能

- [F-026 Agent 开发工作区管理](F-026-agent-development-workspace-management.md)
- [F-029 项目环境模板与预构建](F-029-project-environment-profiles-and-prebuilds.md)
- [F-030 依赖与构建缓存复用](F-030-dependency-and-build-cache-reuse.md)
- [F-033 开发资源观测与故障诊断](F-033-development-resource-observability-and-diagnostics.md)
