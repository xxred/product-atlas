---
id: F-019
title: Runtime 账户连接与用量查看
status: captured
maturity: initial
category: agent-runtime
---

# F-019 Runtime 账户连接与用量查看

## 用户价值

开发者能够了解目标 Runtime 是否已登录、当前以什么账户身份工作，以及账户是否存在可用额度或用量限制，从而判断 Agent 为什么无法运行或何时可能受到额度影响。

## 问题

Coding Agent Runtime 的登录方式、账户计划和使用量查询并不统一。用户仅知道“Runtime 已安装”不足以判断是否能够运行；查询失败也不能简单解释为未登录或额度为零。

## 角色与前置条件

- **角色**：开发者、工作区管理员及使用 CLI 或集成工作台的用户。
- **前置条件**：目标 Runtime 已安装或至少可被识别；用户能够访问 Runtime 自身的登录方式。
- 账户登录与退出应由用户明确触发。

## 主流程

1. 用户查询 Runtime 的登录状态。
2. 若尚未登录，用户启动登录流程，并按照 Runtime 给出的登录指引完成确认或代码输入。
3. 系统再次检查登录状态，显示已登录、未登录或无法确认；可读取时显示账户身份。
4. 用户可以主动退出登录，并再次检查状态。
5. 用户查询账户使用情况时，系统展示 Runtime 能提供的计划、用量窗口、剩余额度或重置信息。
6. 对没有用量数据或无法查询的 Runtime，显示具体的未知、不支持或查询失败状态，不用零值替代。

## 状态变化

| 状态 | 含义 |
|---|---|
| not-checked | 尚未查询账户状态 |
| signed-out | Runtime 确认当前未登录 |
| signing-in | 用户已发起登录，正在完成 Runtime 自身的验证流程 |
| signed-in | Runtime 确认已登录；身份信息可能可见，也可能不可读取 |
| signing-out | 用户已发起退出登录 |
| status-unknown | Runtime 无法明确确认登录状态 |
| usage-loading | 正在查询账户使用情况 |
| usage-available | 已获得当前 Runtime 可提供的用量信息 |
| usage-unavailable | Runtime 不支持该项查询，或当前无法取得有效结果 |

主要流转：not-checked → signed-in / signed-out / status-unknown；signed-out → signing-in → signed-in / signed-out / status-unknown；signed-in → signing-out → signed-out / signed-in / status-unknown。signed-in 可发起 usage-loading → usage-available / usage-unavailable。状态查询与用量查询是独立结果。

## 边界与异常

- 登录流程由各 Runtime 原生支持；不同 Runtime 可能使用浏览器登录、设备代码或其他方式。
- OAR 不接管 Runtime 登录令牌；不能把它描述为统一密码库或凭据托管中心。
- 退出后若 Runtime 或外部凭据仍显示登录，必须呈现实际检查结果，不能一律显示已退出。
- 已登录不保证账户用量接口可用；用量查询失败不等同于账号失效。
- 套餐、额度窗口、重置时间和指标名称因 Runtime 而异；不存在的指标必须省略或标记未知。
- 不应把模型会话的单次用量与账户整体用量混淆。

## 验收标准

- 用户可以单独查看 Runtime 的登录状态。
- 登录和退出由用户主动触发，并显示后续检查结果。
- 状态未知不会被误显示为已登录或未登录。
- 用户能查看当前 Runtime 实际提供的账户计划和用量信息。
- 不支持、暂不可用、没有指标和真实零用量能够区分。
- 页面不会承诺每个 Runtime 都提供统一的额度窗口或重置时间。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-02](../../observations/2026/2026-12-07-oar-runtime-setup.md)。
- 官方来源：[Runtime login](https://github.com/botiverse/oar/blob/main/docs/spec/login.md)、[Account usage](https://github.com/botiverse/oar/blob/main/docs/spec/account-usage.md)。
- 本规格只描述 OAR 官方资料已记录的账户访问和读取能力，不声称本次已完成真实账号登录测试。
