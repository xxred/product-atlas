# Agent 开发执行环境功能

本目录整理 Coding Agent 在真实项目研发过程中使用的开发工作区、执行环境、并行协作、环境准备、缓存、服务预览及资源治理能力。目标场景包括多个 Agent 同时处理同一项目的不同开发任务，例如多个 C# Worktree 并行还原依赖、构建、启动 API 和执行验收。

本目录只描述用户可感知的产品能力，不规定某种容器、进程管理器、代理、缓存服务或工作流引擎，也不把单一产品的实现方式当成通用标准。

## Feature 目录

| ID | 能力 | 主要解决的问题 | 状态 |
|---|---|---|---|
| [F-026](F-026-agent-development-workspace-management.md) | Agent 开发工作区管理 | 代码工作区如何创建、复用、交接和清理 | captured / proposal |
| [F-027](F-027-isolated-execution-environments.md) | 隔离执行环境 | 多个 Agent 如何在互不干扰的环境中运行 | captured / proposal |
| [F-028](F-028-parallel-development-coordination.md) | 并行开发协作与变更整合 | 多个 Agent 如何分工、避免覆盖并整合变更 | captured / proposal |
| [F-029](F-029-project-environment-profiles-and-prebuilds.md) | 项目环境模板与预构建 | 如何统一环境准备并减少重复初始化 | captured / proposal |
| [F-030](F-030-dependency-and-build-cache-reuse.md) | 依赖与构建缓存复用 | 如何减少重复下载、还原和构建产物占用 | captured / proposal |
| [F-031](F-031-development-service-management-and-preview.md) | 开发服务管理与预览访问 | 如何启动、查看、访问和停止每个任务的服务 | captured / proposal |
| [F-032](F-032-development-environment-lifecycle.md) | 开发环境生命周期与恢复 | 如何停止、保留、恢复、归档和销毁环境 | captured / proposal |
| [F-033](F-033-development-resource-observability-and-diagnostics.md) | 开发资源观测与故障诊断 | 如何了解资源占用、冲突原因和处理结果 | captured / proposal |

## 核心概念边界

- **Workspace（工作区）**：承载项目代码及其变更的工作空间；可以关联分支、开发任务和 Agent。
- **Execution Environment（执行环境）**：Agent 执行命令、构建、测试和运行服务所处的环境。一个工作区可以在不同阶段使用不同执行环境。
- **Run（执行实例）**：一次具体的 Agent 任务执行。Run 与工作区、执行环境有关联，但不能简单视为同一个对象。
- **Service（开发服务）**：执行环境中为开发、联调或验收启动的服务，例如 API、Web、数据库或模拟服务。
- **Cache（缓存）**：可重复使用的依赖下载、工具链、构建结果等资源；不等同于代码工作区，也不等同于正式交付产物。

以上是产品概念，不要求与软件内部对象或模块一一对应。

## 与既有功能的关系

- [F-012 Agent 任务管理](../agent-integration/F-012-task-management.md)：表达用户要完成的业务任务；本组管理该任务使用的开发资源。
- [F-013 Agent 任务执行过程与记录](../agent-integration/F-013-run-execution-history.md)：表达一次执行及其记录；本组补充该执行所处的开发环境。
- [F-015 Agent 任务委托与协作](../agent-integration/F-015-agent-delegation.md)：表达 Agent 之间的委托；F-028 进一步描述并行编码时的工作区边界和变更整合。
- [F-017 Agent 任务进度保留与续办](../agent-integration/F-017-task-checkpoint-and-resumption.md)：表达任务进度续办；F-026 与 F-032 描述代码工作区和开发环境如何保留、恢复及交接，不替代任务进度记录。

## 竞品与来源

本组综合参考：
- [LoopForge](../../products/loopforge/product.md)：对话工作区、Run 沙箱、工作区借用、准备状态、依赖缓存、预览服务和资源回收。
- [DevPod](../../products/devpod/product.md)：Dev Container 标准、不同执行位置、预构建和闲置自动停止。
- [Coder](../../products/coder/product.md)：可复用环境模板、工作区生命周期、自动停止和端口访问。
- [GitHub Codespaces](../../products/github-codespaces/product.md)：预构建、端口自动转发、端口标签和访问可见性。
- [Docker](../../products/docker/product.md)：多项目运行隔离、服务网络、构建缓存。
- [Nx](../../products/nx/product.md)：按任务输入复用构建结果及远程缓存。

## 设计原则

1. 代码隔离、运行隔离和资源复用是不同能力，必须分别表达。
2. 默认保护并行任务的独立修改；共享工作区应明确共享范围和协作方式。
3. 依赖缓存可以跨工作区复用，但构建结果只有在输入条件一致时才能复用。
4. 相同内部端口可以在真正隔离的执行环境中重复使用；访问入口必须能区分所属工作区或 Run。
5. 停止运行资源、保留代码、保留缓存和彻底销毁必须是不同操作。
6. 资源占用、服务状态和失败原因应可见；不能只给出“端口被占用”或“启动失败”。
7. 环境能力因操作系统、执行位置和项目要求而异；产品必须如实呈现支持范围，不应假设所有项目都能运行在同一种环境中。

## 证据状态

本组规格为跨产品抽象的功能提案，状态为 captured、成熟度为 proposal。竞品观察记录用于支持设计取舍，不表示任何单一产品完整提供本组所有能力。