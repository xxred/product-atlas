---
id: OBS-20261207-OAR-01
product: oar
observed_at: 2026-12-07
status: captured
verification: official-docs-reviewed
source_url: https://github.com/botiverse/oar
---

# OpenAgentRuntime — 产品身份与覆盖范围

## 来源支持的事实

- 本次研究对象是 Botiverse 维护的 `botiverse/oar`，官方名称为 Open Agent Runtime（OAR）。
- 官方 README 将其定位为面向 Coding Agent Runtime 的 provider-independent programming interface，用于构建 Agent 工作区及其他应用。
- 官方仓库列出多种 Runtime 适配项，包括 Antigravity、Bottega、Claude Code、CodeBuddy Code、Codex、Cursor、DeepSeek Harness、Devin、Factory Droid、Grok Build、Kimi Code、OpenCode、Pi、Qoder 和 Qwen Code；Pi Durable 通过宿主拥有的 Harness 运行。
- 官方 README 还单独列出社区 Runtime。社区适配不应与默认 Runtime 列表混为一谈。
- OAR 的产品入口包括核心开发者包和 CLI 包；官方 README 将安装、账户、模型、会话、观察、工具及子 Agent 能力分别介绍。
- 官方规范明确指出宿主应用承担策略、存储、调度和呈现工作。因此 OAR 不应被描述为内置完整工作台或通用任务管理平台。

## 观察步骤与环境

- 观察日期：2026-12-07。
- 查阅官方仓库 README、产品规范索引及 package manifest。
- 核对项目身份、运行时列表、产品入口和文档声明。
- 未在本次研究中对所有 Runtime 进行安装、登录或真实任务执行。

## 可见行为

从官方文档可确认的开发者可用能力入口包括：Runtime 列表与安装状态、账户登录和用量、可运行模型与配置、会话控制、执行事件、能力清单、Runtime 配置表单、宿主工具和子 Agent。

这些是开发者可集成的能力，不代表 OAR 自带统一图形界面；用户最终看到的工作台形态由使用 OAR 的宿主产品决定。

## 与既有观察的差异

ProductAtlas 既有 F-011 至 F-017 是跨渠道 Agent 任务交互的通用能力提案；本产品观察补充的是 OAR 对 Coding Agent Runtime 的统一控制与观察能力，不替代既有通用 Feature。

## 局限与待验证项

- 只确认 `botiverse/oar`，未将其他名称相近的 Agent Runtime 项目纳入。
- 官方仓库主分支 package manifest 在观察日声明 `0.146.0`；npm 页面核对到的已发布版本为 `0.144.0`。两者分别代表仓库当前源码和已发布包，不应混用。
- Runtime 适配清单不代表每个适配器的所有功能均相同或在所有环境下可用。
- 未对支持列表进行逐一真实安装与交互测试。

## 来源

- [官方项目 README](https://github.com/botiverse/oar/blob/main/README.md)
- [官方产品规范索引](https://github.com/botiverse/oar/blob/main/docs/spec/README.md)
- [核心包清单](https://github.com/botiverse/oar/blob/main/packages/oar/package.json)
- [npm 已发布包](https://www.npmjs.com/package/@botiverse/oar)
- [Runtime 文档目录](https://github.com/botiverse/oar/tree/main/docs/runtimes)
