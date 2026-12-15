---
id: OBS-20261215-CODER-01
product: coder
observed_at: 2026-12-15
status: captured
verification: official-docs-reviewed
source_url: https://coder.com/docs/workspaces/workspace-lifecycle
---

# Coder — 工作区生命周期与服务端口访问

## 来源支持的事实

- Coder Workspace 由模板定义，模板通过 Terraform 描述工作区资源和环境。
- Workspace 生命周期区分 Running、Stopped、Deleted；Failed 和 Unhealthy 是可能出现的异常状态。
- 工作区停止时，持久资源保留，临时资源可销毁并在启动时重建；删除时销毁全部资源。
- Workspace 可以由用户或管理员手动停止，也可以按模板配置的闲置策略自动停止。
- Coder Desktop 通过 VPN 访问工作区中的端口，工作区内服务可通过 workspace-name.coder:PORT 访问，无需用户手动配置每个端口转发。
- 用户也可以通过 CLI、Dashboard 或 SSH 方式访问工作区端口。

## 观察步骤与环境

- 观察日期：2026-12-15。
- 查阅 Coder 官方 Workspace lifecycle、Workspace ports、Workspace scheduling 文档。
- 本次未部署 Coder，也未验证不同基础设施模板的真实资源保留行为。

## 可见行为

用户可以从模板创建 Workspace，查看当前运行状态，手动或自动停止闲置环境。用户能够区分停止和删除；停止后的工作区可以重新启动。开发服务端口可通过桌面客户端或其他转发方式访问。

## 局限与待验证项

- 持久资源和临时资源具体包含什么由模板定义，不能将所有 Workspace 都描述为停止后完整保留所有状态。
- 自动端口访问依赖 Coder Desktop 和工作区网络能力；本机原生工作进程不自动拥有相同行为。
- 本次未验证所有网络模式和权限策略下的端口共享体验。

## 来源

- [Workspace lifecycle](https://coder.com/docs/workspaces/workspace-lifecycle)
- [Workspace ports](https://coder.com/docs/workspaces/workspace-access/port-forwarding)
- [Workspace scheduling](https://coder.com/docs/templates/managing-templates/schedule)
