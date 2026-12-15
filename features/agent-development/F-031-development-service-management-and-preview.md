---
id: F-031
title: 开发服务管理与预览访问
status: captured
maturity: proposal
category: agent-development
---

# F-031 开发服务管理与预览访问

## 用户价值

用户和 Agent 可以方便地启动、停止、检查并访问每个开发任务中的 API、Web、数据库及其他联调服务。不同任务即使运行相同应用、监听相同内部端口，也能获得各自独立的访问入口。

## 问题

Agent 启动服务后，用户可能不知道服务是否仍在运行、是否启动成功、应该访问哪个地址。多个工作树同时启动 API 或前端时，宿主机端口可能冲突；Agent 自行更换端口又容易导致测试地址和配置不一致。

## 角色与前置条件

- **角色**：开发者、执行 Agent、测试或验收 Agent。
- **前置条件**：工作区和执行环境已就绪；项目已定义服务或 Agent 可提供服务名称、启动方式及访问端口。
- 用户具备查看对应工作区服务的权限。

## 主流程

1. Agent 为当前工作区启动一个开发服务，并向用户说明服务名称、用途和访问端口。
2. 系统显示服务启动进度；服务就绪后呈现健康状态、访问地址和所属工作区。
3. 用户可以在服务列表中打开预览、复制访问地址，或通过 REST 客户端访问 API。
4. 用户可以分别停止、重启或查看服务日志；停止某个服务不应影响其他工作区中的同类服务。
5. 当服务无法启动或访问时，系统显示服务状态和可核验的失败原因。
6. 用户可以设置预览访问范围，例如仅自己、项目成员或临时公开；默认采用最小可见范围。

## 服务状态

| 状态 | 含义 |
|---|---|
| not-started | 尚未启动 |
| starting | 正在启动 |
| ready | 服务已就绪 |
| unhealthy | 服务已启动但健康检查未通过 |
| unreachable | 当前无法访问 |
| stopping | 正在停止 |
| stopped | 已停止 |
| failed | 启动或运行失败 |

## 端口与访问规则

- 服务端口首先属于其执行环境；不同隔离环境可以使用相同内部端口。
- 对外访问地址必须能区分所属工作区或 Run，并与服务身份关联。
- 对容器或远程环境，产品应提供平台代理、转发或其他用户可用的访问方式，不要求每个服务都占用一个固定宿主机端口。
- 对共享宿主机端口空间的原生执行环境，系统应明确显示端口冲突风险，并为服务提供可用端口或明确的冲突处理入口。
- 用户可以查看访问范围、有效期和当前服务状态；未经授权的访问应明确拒绝。

## 边界与异常

- 内部端口相同不代表对外访问地址相同；对外入口必须具有任务或工作区范围。
- 服务进程可能在 Agent 当前轮结束后继续运行，也可能随环境停止或回收而终止；系统应说明其生命周期。
- 服务启动成功不等于应用通过测试或验收。
- 只支持 HTTP 的预览入口不能冒充数据库、消息队列等 TCP 服务的通用管理界面；非 HTTP 服务应呈现真实支持的连接方式。
- 访问权限、公开期限和服务关闭动作必须有明确反馈。
- 若代理无法访问服务，应区分“服务没有监听”“环境不可达”和“访问权限不足”。

## 验收标准

- 用户可以按工作区查看服务名称、用途、端口、状态和访问地址。
- Agent 可以启动、查询和停止指定服务，不会误停其他任务的同类服务。
- 两个隔离环境中相同内部端口的服务可以同时运行，并获得各自的访问入口。
- 原生环境发生端口冲突时，系统不会仅返回无上下文的错误消息。
- 用户可以控制预览地址的可见范围，并看到访问权限和有效期。
- 服务不可用时能区分启动失败、健康异常、环境不可达和权限问题。
- 环境被停止或销毁时，用户能知道其中服务是否随之停止。

## 证据与说明

- LoopForge：持续预览服务由工作区独立管理；开发服务器访问通过所属 Run 定位到对应环境内的 localhost 端口。[Workspace preview service](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/workspace_preview_service.go)、[Dev server access](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/browser_devserver.go)。
- Docker Compose：服务在项目网络内通过服务名互访，项目名用于区分多份运行实例；映射到宿主机的端口仍需避免冲突。[Networking in Compose](https://docs.docker.com/compose/how-tos/networking)、[Project name](https://docs.docker.com/compose/how-tos/project-name/)。
- Coder：工作区服务端口可以通过自动端口转发或受控代理访问。[Workspace ports](https://coder.com/docs/workspaces/workspace-access/port-forwarding)。
- GitHub Codespaces：端口可自动转发、添加标签，并按私有、组织或公开范围分享。[Forwarding ports](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)。

## 相关功能

- [F-027 隔离执行环境](F-027-isolated-execution-environments.md)
- [F-032 开发环境生命周期与恢复](F-032-development-environment-lifecycle.md)
- [F-033 开发资源观测与故障诊断](F-033-development-resource-observability-and-diagnostics.md)
