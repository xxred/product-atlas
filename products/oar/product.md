---
id: P-OAR
name: OpenAgentRuntime (OAR)
status: captured
category: developer-tooling
---

# OpenAgentRuntime (OAR)

## 定位

OAR（Open Agent Runtime）是 Botiverse 发布的、面向 Coding Agent Runtime 的跨运行时产品接口与命令行工具。它为开发者提供统一的运行时发现、会话控制、执行观察和扩展能力，帮助开发者构建 Agent 工作区及其他应用。

OAR 本身不是面向终端用户的完整 Agent 工作台，也不是通用 Agent 编排平台。官方文档明确由宿主应用负责用户体验、策略、存储、调度和呈现；OAR 提供的是可供这些应用使用的运行时能力。

本档案只指向 `botiverse/oar`。名称相似的其他 Open Agent Runtime / Agent Runtime 项目不属于本产品。

## 官方入口

- 官方仓库：[botiverse/oar](https://github.com/botiverse/oar)
- 核心包：[npm @botiverse/oar](https://www.npmjs.com/package/@botiverse/oar)
- 命令行包：[npm @botiverse/oar-cli](https://www.npmjs.com/package/@botiverse/oar-cli)
- 官方规范目录：[docs/spec](https://github.com/botiverse/oar/tree/main/docs/spec)
- Runtime 适配说明：[docs/runtimes](https://github.com/botiverse/oar/tree/main/docs/runtimes)

## 平台与版本

- 产品形态：开发者库、命令行工具；官方资料另提供浏览器侧观察能力及由宿主拥有的 Pi Durable 示例。
- 当前核对日期：2026-12-07。
- 官方仓库 `main` 分支的 `packages/oar/package.json` 与 CLI package manifest 均声明版本 `0.146.0`。
- 本次核对到的 npm 公布版本为 `0.144.0`。仓库主分支版本与已发布包版本是不同口径，不应视为同一发布状态。
- 仓库声明 Node.js 运行要求为 24 或更高版本；浏览器能力有独立的运行环境要求，具体以官方文档为准。
- 本记录是 2026-12-07 对官方仓库和包清单的文档核对，不表示每个 Runtime 均在本次环境中完成安装、登录和实测。

## 官方文档

- [项目 README](https://github.com/botiverse/oar/blob/main/README.md)
- [产品能力规范索引](https://github.com/botiverse/oar/blob/main/docs/spec/README.md)
- [Runtime 安装](https://github.com/botiverse/oar/blob/main/docs/spec/install.md)
- [Runtime 更新](https://github.com/botiverse/oar/blob/main/docs/spec/update.md)
- [账户登录与状态](https://github.com/botiverse/oar/blob/main/docs/spec/login.md)
- [账户用量](https://github.com/botiverse/oar/blob/main/docs/spec/account-usage.md)
- [Runtime 能力清单](https://github.com/botiverse/oar/blob/main/docs/spec/inventory.md)
- [配置表单](https://github.com/botiverse/oar/blob/main/docs/spec/config-form.md)
- [会话与输入](https://github.com/botiverse/oar/blob/main/docs/spec/conversation.md)
- [执行记录流](https://github.com/botiverse/oar/blob/main/docs/spec/record-stream.md)
- [子 Agent](https://github.com/botiverse/oar/blob/main/docs/spec/subagents.md)

## 主要能力范围

1. 发现已安装的 Runtime，查看版本与可用性，并按用户请求安装或更新。
2. 通过 Runtime 自身的登录方式完成登录、登出和登录状态查询；在 Runtime 支持时查看账户计划、用量窗口和重置信息。
3. 查询当前安装及账户条件下可运行的模型，以及模型支持的推理强度和服务档位。
4. 创建或恢复 Runtime 原生会话，向会话发送输入，并使用 Runtime 实际支持的会话控制能力。
5. 观察会话产生的执行事件、输入输出、工具活动和 Agent 归属；宿主可据此展示活动与结果。
6. 查询当前工作目录相关的 Skills、Commands、MCP Servers 和 Tools 清单。
7. 在已提供配置表单的 Runtime 范围内，取得可供用户界面呈现的配置项。
8. 向 Agent 暴露宿主提供的工具，并通过子 Agent 能力把工作委托给其他 Runtime。

## 能力边界

- OAR 不提供完整的用户工作台；宿主应用决定如何组织页面、通知、权限策略、存储和调度。
- OAR 不提供通用业务任务中心、跨会话任务计划、定时调度或统一通知服务。
- Runtime 是否支持 steer、withdraw、模型档位、库存查询、配置表单、账户用量等能力存在差异；缺失能力必须表现为不支持，不能显示为空数据或假装成功。
- 恢复会话是继续 Runtime 原生对话，不等同于 OAR 管理任意业务任务的持久化检查点。
- 子 Agent 能力属于任务委托场景，应与 ProductAtlas 的通用规格 [F-015](../../features/agent-integration/F-015-agent-delegation.md) 关联，而不是重复定义。
- OAR 的事件观察不意味着宿主已经获得长期历史浏览界面；历史保存和展示属于宿主产品责任。
- 文档提及模型请求上下文等观察能力时，必须以 Runtime 实际支持情况为前提；不得将模型隐藏思维过程作为产品输出。

## 关联观察

- [Runtime 身份与覆盖范围](../../observations/2026/2026-12-07-oar-identity.md)
- [Runtime 安装、账户与模型](../../observations/2026/2026-12-07-oar-runtime-setup.md)
- [会话、控制与执行事件](../../observations/2026/2026-12-07-oar-session-records.md)
- [能力清单、配置与扩展](../../observations/2026/2026-12-07-oar-extensions.md)

## 关联功能

- [OAR Runtime 能力目录](../../features/agent-runtime/README.md)
- [F-015 Agent 任务委托与协作](../../features/agent-integration/F-015-agent-delegation.md)
- [F-016 Agent 任务进度与结果汇报](../../features/agent-integration/F-016-agent-progress-and-result-reporting.md)
- [F-017 Agent 任务进度保留与续办](../../features/agent-integration/F-017-task-checkpoint-and-resumption.md)

## 待验证项

- 各 Runtime 在目标操作系统、登录状态、版本和账户计划下的实际可用性。
- 各适配器的能力声明是否与当前安装版本的真实行为一致。
- 运行时表单、账户用量、库存读取和会话控制的当前支持矩阵。
- 本次未通过真实账户执行登录、创建会话、控制任务和中断恢复测试；相关观察保持 captured。
