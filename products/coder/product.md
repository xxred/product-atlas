---
id: P-CODER
name: Coder
status: captured
category: developer-tooling
---

# Coder

## 定位

Coder 是可自托管的云开发环境与 AI Coding Agent 工作区平台。它通过可复用的 Workspace Template 管理不同基础设施上的开发工作区，并提供远程连接、端口访问和生命周期治理。

## 官方入口

- 官方文档：[Coder Docs](https://coder.com/docs)
- Workspace 生命周期：[Workspace lifecycle](https://coder.com/docs/workspaces/workspace-lifecycle)
- 端口访问：[Workspace ports](https://coder.com/docs/workspaces/workspace-access/port-forwarding)
- Workspace 调度：[Workspace scheduling](https://coder.com/docs/templates/managing-templates/schedule)

## 平台与版本

- 产品形态：自托管开发环境平台。
- 工作区可以部署在云虚拟机、Kubernetes、Docker 等基础设施上；实际支持范围以模板和部署配置为准。
- 当前核对日期：2026-12-15。
- 本记录基于官方文档，不代表已在目标基础设施上完成部署验证。

## 主要能力范围

- 通过模板定义可重复创建的开发工作区。
- 区分运行、停止、删除及异常状态。
- 区分停止时保留的持久资源与可销毁的临时资源。
- 支持闲置自动停止和工作区休眠清理。
- 通过 Coder Desktop、CLI、Dashboard 或 SSH 访问工作区端口。

## 能力边界

- Coder 是开发环境平台，不是完整的 Coding Agent 交付流程产品。
- 端口自动访问依赖 Coder 的工作区网络和客户端能力；本机原生进程并不会因此自动获得相同隔离。

## 关联观察

- [2026-12-15 Coder 工作区观察](../../observations/2026/2026-12-15-coder-workspaces.md)

## 关联功能

- [F-027 隔离执行环境](../../features/agent-development/F-027-isolated-execution-environments.md)
- [F-031 开发服务管理与预览访问](../../features/agent-development/F-031-development-service-management-and-preview.md)
- [F-032 开发环境生命周期与恢复](../../features/agent-development/F-032-development-environment-lifecycle.md)
