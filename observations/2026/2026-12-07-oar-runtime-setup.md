---
id: OBS-20261207-OAR-02
product: oar
observed_at: 2026-12-07
status: captured
verification: official-docs-reviewed
source_url: https://github.com/botiverse/oar/blob/main/docs/spec/install.md
---

# OpenAgentRuntime — Runtime 安装、账户与模型

## 来源支持的事实

- OAR 能发现 Runtime 的安装情况，并提供安装计划与安装操作；安装计划用于说明操作条件，不会执行安装或改变用户安装配置。
- 只有在用户或宿主明确发起安装时，OAR 才执行相应操作；安装结果会再次检查 Runtime 是否真正可用，而不只依据安装程序的退出结果。
- OAR 可调用 Runtime 自己提供的更新方式进行更新；更新前可检查可用版本，更新后还需重新确认版本和可用性。
- OAR 提供 Runtime 原生登录、登出和登录状态查询入口。官方说明登录凭据由 Runtime 自己处理，OAR 不接管其登录令牌。
- OAR 可查询账户计划和使用量窗口；具体指标、重置时间和可查询方式因 Runtime 而异。
- OAR 可查询当前安装和账户条件下可运行的模型，模型可能附带推理强度和服务档位信息。不能仅根据模型名称推断其支持的全部选项。

## 观察步骤与环境

- 观察日期：2026-12-07。
- 查阅官方 Runtime install、update、login、account-usage 和 README 文档。
- 对照官方 CLI 使用说明确认用户能够触发的动作。
- 未使用真实账号执行登录、登出、更新或用量查询。

## 可见行为

开发者可以先查看 Runtime 是否已安装及当前版本，再查看可执行的安装计划。用户确认后才发起安装或更新，并根据操作后的状态判断结果。

账户相关操作通过 Runtime 自己的登录方式进行；用户可以查询登录状态和账户用量。若某项 Runtime 不支持相关查询，结果应表现为不支持或无法确认，而不是把未知值显示为零。

模型列表依当前安装、登录和账户条件变化。用户选择不被 Runtime 支持的模型参数时，OAR 文档规定应明确拒绝，不应静默改用其他参数。

## 与既有观察的差异

本观察聚焦开发者在创建会话之前对 Runtime 可用性、账户和模型的准备工作，不描述通用 Agent 任务生命周期，也不代表存在统一账户中心或跨 Runtime 凭据管理界面。

## 局限与待验证项

- 不同 Runtime 的安装方式、最低版本、更新支持、登录体验和用量指标不同。
- 部分 Runtime 可能只能提供安装指引，而不能由 OAR 直接完成操作。
- 账户已登录与账户用量可读取是不同状态；查询失败不必然代表登录失效。
- 需在目标 Runtime、版本和账户环境下逐项确认真实行为。

## 来源

- [Runtime install](https://github.com/botiverse/oar/blob/main/docs/spec/install.md)
- [Runtime update](https://github.com/botiverse/oar/blob/main/docs/spec/update.md)
- [Runtime login](https://github.com/botiverse/oar/blob/main/docs/spec/login.md)
- [Account usage](https://github.com/botiverse/oar/blob/main/docs/spec/account-usage.md)
- [Runtime capability overview](https://github.com/botiverse/oar/blob/main/docs/spec/orientation.md)
- [官方 CLI 说明](https://github.com/botiverse/oar/tree/main/packages/cli)
