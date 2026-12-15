---
id: P-CODESPACES
name: GitHub Codespaces
status: captured
category: developer-tooling
---

# GitHub Codespaces

## 定位

GitHub Codespaces 是由 GitHub 提供的云开发环境。开发者可以在浏览器或桌面 IDE 中使用项目开发容器，管理端口转发，并通过预构建缩短 Codespace 创建时间。

## 官方入口

- 官方文档：[GitHub Codespaces](https://docs.github.com/en/codespaces)
- 预构建：[Prebuilding your codespaces](https://docs.github.com/en/codespaces/prebuilding-your-codespaces)
- 端口转发：[Forwarding ports in your codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)
- 开发环境：[Developing in a codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace)

## 平台与版本

- 产品形态：托管云开发环境。
- 当前核对日期：2026-12-15。
- 预构建可用范围受 GitHub 账户、组织计划及仓库策略影响；具体以 GitHub 官方文档为准。

## 主要能力范围

- 基于仓库开发环境配置创建 Codespace。
- 按分支和区域配置预构建。
- 自动或手动转发开发服务端口。
- 为转发端口添加标签并设置访问可见性。
- 支持停止、启动和重建开发环境。

## 能力边界

- Codespaces 是托管开发环境，不提供通用 Agent 任务协调或多 Agent 代码合并管理。
- 端口转发的私有、组织和公开范围受账户计划及组织策略限制。

## 关联观察

- [2026-12-15 GitHub Codespaces 观察](../../observations/2026/2026-12-15-github-codespaces.md)

## 关联功能

- [F-029 项目环境模板与预构建](../../features/agent-development/F-029-project-environment-profiles-and-prebuilds.md)
- [F-031 开发服务管理与预览访问](../../features/agent-development/F-031-development-service-management-and-preview.md)
