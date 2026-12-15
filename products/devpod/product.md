---
id: P-DEVPOD
name: DevPod
status: captured
category: developer-tooling
---

# DevPod

## 定位

DevPod 是用于创建可复现开发环境的开源工具。它以 Dev Container 描述开发环境，并通过 Provider 将环境放在本机、可访问的远程机器或云端基础设施中。

## 官方入口

- 官方文档：[DevPod Docs](https://devpod.sh/docs/what-is-devpod)
- GitHub：[loft-sh/devpod](https://github.com/loft-sh/devpod)
- 闲置自动停止：[Auto-Inactivity Timeout](https://devpod.sh/docs/developing-in-workspaces/inactivity-timeout)

## 平台与版本

- 产品形态：本地客户端、命令行和开发环境管理工具。
- Provider 覆盖本机、远程机器及云环境；具体能力依 Provider 而异。
- 当前核对日期：2026-12-15。
- 本记录基于官方文档与仓库说明，不代表所有 Provider 均已逐一实测。

## 主要能力范围

- 以 Dev Container 描述可复现开发环境。
- 通过不同 Provider 选择环境运行位置。
- 创建和管理多个开发工作区。
- 支持预构建和闲置自动停止。
- 停止后保留环境数据与状态，并在重新打开时恢复。

## 能力边界

- DevPod 主要管理开发环境，不等同于 Coding Agent 任务编排、代码评审或交付流程平台。
- 端口访问、资源控制和持久化行为可能随 Provider 改变。

## 关联观察

- [2026-12-15 DevPod 开发环境观察](../../observations/2026/2026-12-15-devpod-workspaces.md)

## 关联功能

- [F-027 隔离执行环境](../../features/agent-development/F-027-isolated-execution-environments.md)
- [F-029 项目环境模板与预构建](../../features/agent-development/F-029-project-environment-profiles-and-prebuilds.md)
- [F-032 开发环境生命周期与恢复](../../features/agent-development/F-032-development-environment-lifecycle.md)
