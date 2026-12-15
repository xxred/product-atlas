---
id: OBS-20261215-LOOPFORGE-01
product: loopforge
observed_at: 2026-12-15
status: captured
verification: official-source-reviewed
source_url: https://github.com/Tencent/LoopForge
---

# LoopForge — Agent 开发工作区与执行环境

## 来源支持的事实

- LoopForge 将 Main Bot 对话与 LOOP 工作流作为两种主要工作方式；对话按需打开工作区，LOOP 按流程执行 Agent、脚本和人工关口。
- 产品把 Coding Agent CLI 作为实际执行者，平台负责其外部的角色、沙箱、检查点、历史和交付流程。
- 架构文档说明一个 Run 拥有一个 Sandbox/Workspace；同一 Run 中的并行分支可在该 Run 工作区内并发执行。
- 对话工作区可以绑定到既有 LOOP 工作区；文档描述了工作区释放、快照、恢复和工作区借用等用户行为。
- 当前 Sandbox Manager 为相同环境定义复用内容寻址的 Docker 镜像；镜像缓存以 Dockerfile 内容及关联文件计算摘要。
- 当前依赖缓存按 Run 目录组织，并在执行环境中配置 npm、pnpm、Yarn、Pip 和 Go Module 缓存路径。
- 本次核对的依赖缓存环境变量映射未包含 NuGet；不应把它描述为已有的 NuGet 缓存能力。
- 开发服务器访问按 Run 查找对应执行环境，并在该环境网络范围内访问 localhost 端口；持续预览服务管理当前要求 Docker 工作区。
- 当前 Native Sandbox 根据操作系统解析为 Linux Bubblewrap 或 macOS Seatbelt；源码测试明确拒绝 Windows Native Sandbox。
- 工作区清理区分销毁工作区、回收容器、保留或清理依赖缓存等操作。

## 观察步骤与环境

- 观察日期：2026-12-15。
- 查阅官方 README、中文 README、架构文档、对话工作区文档及公开源码。
- 重点核对：Run 与 Workspace 的关系、沙箱创建、镜像缓存、依赖缓存、开发服务预览、工作区回收和 Native Sandbox 平台边界。
- 本次未在真实环境中安装 LoopForge，也未实际创建并发任务或测量资源占用。

## 可见行为

用户可在对话工作区或 LOOP 执行中使用项目工作区；工作区可以在对话与后续流程之间交接。Run 能查看自己的执行环境和工作区准备状态。Docker 工作区的开发服务可被独立启动、查询和停止，用户通过平台提供的预览访问对应服务。

## 与其他产品的差异

- 相比只管理 Dev Container 的工具，LoopForge 还包含 Agent 角色、Run、LOOP 流程、人工关口、交付物和工作区交接。
- 相比单纯按 Worktree 隔离代码，它进一步管理运行沙箱、服务预览和工作区回收。
- 它的依赖缓存设计按 Run 分开，并不是所有 Run 共用的一个全局依赖缓存；本次核对也未发现 NuGet 缓存映射。
- 它的服务预览通过所属执行环境访问内部端口；这不等于为 Windows 原生进程提供统一端口隔离。

## 局限与待验证项

- 公开文档和源码核对不等于真实产品运行测试；不同部署方式、执行机和项目模板可能有不同表现。
- 同一 Run 内共享工作区的并行分支不等于每个子 Agent 都有独立文件隔离；代码变更是否冲突仍取决于任务分工。
- 持续预览服务管理当前限定 Docker 工作区；Windows Native Sandbox 不在当前支持范围内。
- 未测量镜像、依赖缓存和工作区回收的实际磁盘收益。
- 未验证多个远程 Runner、不同用户权限和外部数据库同时使用时的全部边界。

## 来源

- [官方仓库与 README](https://github.com/Tencent/LoopForge)
- [中文 README](https://github.com/Tencent/LoopForge/blob/main/README.zh-CN.md)
- [架构说明](https://github.com/Tencent/LoopForge/blob/main/docs/architecture.md)
- [对话工作区与项目沙箱](https://github.com/Tencent/LoopForge/blob/main/docs/conversation-workspaces.md)
- [Sandbox Manager](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_manager.go)
- [依赖缓存](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_dependency_cache.go)
- [镜像缓存](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_image_cache.go)
- [开发服务器访问](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/browser_devserver.go)
- [持续预览服务](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/workspace_preview_service.go)
- [工作区清理](https://github.com/Tencent/LoopForge/blob/main/internal/engine/workspace_cleanup.go)
- [Native Sandbox 平台测试](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_native_test.go)
