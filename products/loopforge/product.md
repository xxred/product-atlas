---
id: P-LOOPFORGE
name: LoopForge
status: captured
category: developer-tooling
---

# LoopForge

## 定位

LoopForge 是腾讯开源的自托管 Coding Agent 工作流与交付工作台。用户可以与 Main Bot 对话，也可以运行可复用的 LOOP 流程；平台围绕现有 Coding Agent CLI 提供工作区、执行环境、流程节点、人工关口、检查点和交付记录。

本档案指向 Tencent 维护的 LoopForge 平台版，不将已计划下线的 Local 版视为当前主要产品形态。

## 官方入口

- GitHub：[Tencent/LoopForge](https://github.com/Tencent/LoopForge)
- 中文产品说明：[README.zh-CN.md](https://github.com/Tencent/LoopForge/blob/main/README.zh-CN.md)
- 架构说明：[architecture.md](https://github.com/Tencent/LoopForge/blob/main/docs/architecture.md)
- 对话工作区与项目沙箱：[conversation-workspaces.md](https://github.com/Tencent/LoopForge/blob/main/docs/conversation-workspaces.md)

## 平台与版本

- 产品形态：自托管 Web 工作台、工作流与执行机器。
- 主要运行方式：Docker 沙箱或受支持的执行机器。
- 当前核对日期：2026-12-15。
- 仓库许可证声明为 MIT；第三方依赖保留各自许可证，使用前应核对仓库 LICENSE 和第三方声明。
- 本记录基于官方 README、文档和公开源码核对，不代表已在本地完成安装与生产验证。

## 主要能力范围

- 对话工作区与可复用 LOOP 工作流。
- Run 级工作区和 Sandbox 管理。
- 工作区准备状态、交接、检查点、恢复与空闲回收。
- Docker 镜像缓存、依赖缓存和工作区清理。
- 开发服务预览、服务状态与远程 Runner 预览访问。
- Agent CLI、日志、事件和交付物管理。

## 能力边界

- 同一 Run 的并行分支可以共享该 Run 的执行环境和工作区；不能将其误解为每个子 Agent 都有独立 Worktree。
- 当前源码中的依赖缓存映射覆盖 npm、pnpm、Yarn、Pip 和 Go Module；本次核对的映射未包含 NuGet。
- 持续预览服务的专用管理能力当前限定于 Docker 工作区。
- Native Sandbox 当前按 Linux Bubblewrap 和 macOS Seatbelt 处理；Windows Native Sandbox 不在当前支持范围内。
- LoopForge 的服务访问代理不是通用宿主机端口分配器；原生执行环境仍需考虑宿主机端口冲突。

## 关联观察

- [2026-12-15 LoopForge 执行环境与工作区观察](../../observations/2026/2026-12-15-loopforge-development-workspaces.md)

## 关联功能

- [Agent 开发执行环境功能](../../features/agent-development/README.md)
