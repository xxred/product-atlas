---
id: F-026
title: Agent 开发工作区管理
status: captured
maturity: proposal
category: agent-development
---

# F-026 Agent 开发工作区管理

## 用户价值

用户可以为每项开发任务创建或选择独立的代码工作区，让多个 Agent 在同一项目中并行修改代码，同时保留每项工作的变更、上下文和交接关系，避免不同任务意外写入同一份代码。

## 问题

多个 Agent 同时处理一个项目时，仅创建不同会话并不能隔离文件修改。用户需要知道 Agent 正在哪个工作区工作、使用哪个代码分支、工作区是否仍被占用，以及任务交给其他 Agent 后已有改动是否保留。

代码工作区也不等于运行环境：独立工作目录不自动隔离服务进程、网络端口、数据库或依赖缓存。

## 角色与前置条件

- **角色**：开发者、任务负责人、执行 Agent。
- **前置条件**：项目仓库可访问；用户具备创建、查看或交接目标工作区的权限。
- 新建工作区时，用户可以选择项目、基线版本和关联任务；继续使用时，用户可以选择已有工作区。

## 主流程

1. 用户为开发任务选择“新建独立工作区”或“继续使用已有工作区”。
2. 新建时，系统展示项目、基线、工作分支、关联任务和执行者，并显示工作区准备进度。
3. 工作区就绪后，Agent 在该工作区开展代码阅读、修改、构建和测试；用户可以查看工作区当前状态和变更摘要。
4. 用户可以将工作区交给另一个 Agent 或后续任务继续使用。交接前系统说明当前执行者、未完成工作和是否存在未提交变更。
5. 接收方确认后继续使用原有工作区；交接过程不得悄悄丢弃已有文件和变更。
6. 任务完成后，用户可以保留工作区供后续检查、继续开发，或在确认没有需要保留的改动后清理。

## 工作区状态

| 状态 | 含义 |
|---|---|
| creating | 工作区正在创建 |
| preparing | 工作区正在准备项目内容 |
| ready | 工作区已就绪，可以使用 |
| in-use | 当前有 Agent 或用户正在使用 |
| handoff-pending | 正在等待交接确认 |
| checkpointed | 工作区内容已保留，可稍后恢复 |
| released | 当前执行者已释放工作区，但工作区仍可保留 |
| cleanup-pending | 工作区等待清理 |
| failed | 创建、准备或恢复失败 |
| deleted | 工作区已删除 |

典型流转：creating → preparing → ready → in-use；in-use → handoff-pending → in-use；in-use → checkpointed / released；released / checkpointed → in-use；released → cleanup-pending → deleted。失败状态应允许查看原因，并在条件恢复后重试。

## 边界与异常

- 同一工作区可以被后续执行接续使用，但多个 Agent 同时写入同一工作区时，必须明确这是协同编辑还是共享任务；不得把“同一会话”当成写入互不冲突的保证。
- 独立工作区不代表服务、网络和数据库也已隔离，相关行为见 [F-027](F-027-isolated-execution-environments.md) 和 [F-031](F-031-development-service-management-and-preview.md)。
- 工作区交接失败时，原工作区及原负责人的状态必须保持可见，不应出现双方都无法继续使用的模糊状态。
- 删除工作区前应提示尚未提交、未推送或未交付的变更；无法判断是否可丢弃时，应优先保留并要求用户决定。
- 工作区释放不等同于删除任务，也不等同于停止所有关联服务。

## 验收标准

- 用户可以为同一项目的不同开发任务创建可区分的工作区。
- 用户能看到工作区所属项目、基线、分支、关联任务、当前执行者和使用状态。
- Agent 可以在工作区准备完成后开始工作；准备失败时能看到失败原因。
- 工作区可以被后续 Agent 或任务明确接续，已有修改不会因交接而丢失。
- 多个 Agent 同时使用同一工作区时，用户能看到共享关系及写入风险。
- 删除前会呈现未提交或未交付变更的风险；清理结果可确认。
- 用户能区分工作区释放、保留、恢复和删除。

## 证据与说明

- LoopForge：对话工作区可绑定既有 LOOP 工作区，并在工作区释放、检查点和恢复后继续使用；[Conversation workspaces](https://github.com/Tencent/LoopForge/blob/main/docs/conversation-workspaces.md)。
- LoopForge：Run 工作区及沙箱管理见 [Sandbox Manager](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_manager.go)。
- DevPod：以独立开发环境承载工作，不将代码工作区与 Agent 会话混为一谈；[What is DevPod?](https://devpod.sh/docs/what-is-devpod)。
- 本 Feature 是跨产品提案，不表示任一竞品提供完全相同的工作区交接语义。

## 相关功能

- [F-027 隔离执行环境](F-027-isolated-execution-environments.md)
- [F-028 并行开发协作与变更整合](F-028-parallel-development-coordination.md)
- [F-032 开发环境生命周期与恢复](F-032-development-environment-lifecycle.md)
- [F-017 Agent 任务进度保留与续办](../agent-integration/F-017-task-checkpoint-and-resumption.md)
