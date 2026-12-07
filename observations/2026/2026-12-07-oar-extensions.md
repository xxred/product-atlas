---
id: OBS-20261207-OAR-04
product: oar
observed_at: 2026-12-07
status: captured
verification: official-docs-reviewed
source_url: https://github.com/botiverse/oar/blob/main/docs/spec/inventory.md
---

# OpenAgentRuntime — 能力清单、配置表单与扩展

## 来源支持的事实

- OAR 提供四类独立 Runtime 清单查询：Skills、Commands、MCP Servers 和 Tools。
- 清单查询面向指定工作目录和 Runtime 的配置，不要求先创建正在执行的 Agent 会话；它不等同于某次会话实际加载的全部能力。
- 清单结果会区分完整、部分、失败和不支持等情况。部分结果不应被展示成完整目录；不支持也不能被误显示成空清单。
- OAR 提供配置表单能力，但官方文档明确其支持范围尚不完整：表单包已发布，官方文档记录 Grok 有已交付表单；机器能力报告仍为草案，其他 Runtime 的迁移并不完整。
- OAR 可以让宿主向 Runtime 提供工具能力，并让 Agent 在会话中使用宿主提供的能力；具体工具授权和用户审批体验由宿主及 Runtime 的行为决定。
- OAR 提供子 Agent 委托入口，可让 Agent 将工作交给其他 Runtime；官方说明对子 Agent 的并发数量和递归深度有约束，并提醒子 Agent 可能拥有其运行环境中的完整权限。

## 观察步骤与环境

- 观察日期：2026-12-07。
- 查阅官方 inventory、config-form、subagents 规范、README 和 CLI 使用说明。
- 未在真实 Runtime 环境中安装或调用 MCP 工具，也未测试表单渲染。

## 可见行为

开发者可以在任务执行前查看 Runtime 可用的 Skills、Commands、MCP Servers 和 Tools，判断是否具备完成任务所需的能力。展示时需要标出清单范围及是否完整。

宿主可将自己的工具能力提供给 Agent；在执行界面中，用户应能区分 Agent 正在调用工具、工具已返回结果或调用失败。工具授权和审批交互不能仅凭 OAR 的工具接入能力推断为已经提供。

配置表单只在实际受支持的 Runtime 上出现。子 Agent 委托则应在用户可见的任务协作关系中呈现，复用 ProductAtlas 既有 F-015 规格。

## 与既有观察的差异

- F-015 已描述通用 Agent 任务委托与协作，本观察只补充 OAR 的跨 Runtime 子 Agent 能力及权限边界。
- PAT-007 已总结主责 Agent 与协作 Agent 的可复用交互关系，本次不新增单一来源的重复模式。
- 清单发现、配置表单和宿主工具接入是面向开发者的独立能力，不属于通用任务管理。

## 局限与待验证项

- 清单范围依 Runtime、工作目录和配置而异；不是会话级的绝对事实。
- 部分清单结果必须标记 partial；未支持查询必须标记 unsupported。
- Agent 配置表单属于有限交付，不能宣称所有 Runtime 都支持动态表单。
- 子 Agent 的并发与递归限制、执行权限和隔离边界需在具体 Runtime 中核对；不得将“委托支持”描述为自动安全的沙箱。
- OAR 不提供统一的工具审批策略；宿主须自行明确授权范围和用户反馈。
- 本次没有真实工具调用或子 Agent 委托的现场验证记录。

## 来源

- [Runtime inventory](https://github.com/botiverse/oar/blob/main/docs/spec/inventory.md)
- [Runtime config forms](https://github.com/botiverse/oar/blob/main/docs/spec/config-form.md)
- [Subagents](https://github.com/botiverse/oar/blob/main/docs/spec/subagents.md)
- [Runtime matrix — host-served tools](https://github.com/botiverse/oar/blob/main/docs/spec/runtime-matrix.md)
- [Official CLI README](https://github.com/botiverse/oar/tree/main/packages/cli)
