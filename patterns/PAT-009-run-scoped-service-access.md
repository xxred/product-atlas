---
id: PAT-009
title: 按执行范围隔离服务与访问入口
status: captured
---

# PAT-009 按执行范围隔离服务与访问入口

## 定义

开发服务在各自的工作区或执行环境内运行；对外访问入口绑定到对应的工作区或 Run。不同任务可以复用相同的内部端口，但用户访问时始终能定位到正确的服务实例。

## 解决的问题

多个开发任务经常启动相同类型的 API、Web 或测试服务。如果所有服务都争抢宿主机的固定端口，Agent 就需要临时改端口，导致环境配置、验收步骤和访问地址不一致。

## 交互规则

- 服务列表按项目、工作区或 Run 分组，显示服务名称、用途、内部端口和当前状态。
- 访问入口体现其所属执行范围，不仅依赖端口数字区分服务。
- 端口转发或预览访问范围默认最小化，允许用户查看和调整可见性。
- 服务访问失败时，区分服务未监听、执行环境不可达和权限不足。
- 不具备独立网络范围的执行环境不能宣称内部端口天然隔离，应提供明确冲突反馈。

## 适用边界

容器、远程工作区、Codespaces 等环境可以提供环境内服务入口；本机原生进程仍可能共享宿主机端口空间。该模式不意味着任意 TCP 服务都能通过浏览器预览。

## 关联功能

F-027、F-031、F-033

## 来源

- LoopForge [开发服务器访问](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/browser_devserver.go)
- Docker Compose [Networking](https://docs.docker.com/compose/how-tos/networking)
- Coder [Workspace ports](https://coder.com/docs/workspaces/workspace-access/port-forwarding)
- GitHub Codespaces [Forwarding ports](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)
