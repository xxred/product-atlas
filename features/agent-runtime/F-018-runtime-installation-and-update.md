---
id: F-018
title: Coding Agent Runtime 发现、安装与更新
status: captured
maturity: initial
category: agent-runtime
---

# F-018 Coding Agent Runtime 发现、安装与更新

## 用户价值

开发者能够了解当前环境中有哪些 Coding Agent Runtime 可用、各自版本和安装状态，并在需要时按明确步骤安装或更新，减少因运行时缺失或版本不兼容而无法启动 Agent 的情况。

## 问题

不同 Coding Agent 由不同厂商提供，安装状态、安装方式、最低支持版本和更新方式并不一致。宿主应用若无法辨别“未安装”“已安装但版本不支持”和“当前环境无法检查”，就容易给用户错误的可用性结论。

## 角色与前置条件

- **角色**：集成 OAR 的应用开发者、工作区管理员或使用 CLI 的开发者。
- **前置条件**：当前环境已选择目标 Runtime；安装或更新所需的系统条件满足，或用户能够按提示自行完成。
- 安装和更新必须由用户或宿主明确发起，不应因为发现缺失就静默改变用户环境。

## 主流程

1. 用户查看 Runtime 列表或查询指定 Runtime。
2. 系统展示识别结果：是否可用、版本信息，以及不可用或不支持的原因。
3. 对未安装的 Runtime，用户先查看安装计划及其限制。
4. 用户决定安装后发起安装；如果当前环境无法自动安装，系统提供厂商指引或说明缺少的条件。
5. 安装结束后重新检查 Runtime。只有重新检查确认可用，才显示安装成功。
6. 对已安装 Runtime，用户可以查询是否存在更新；用户确认后执行更新。
7. 更新后重新检查版本与可用性，并显示实际结果。

## 状态变化

| 状态 | 含义 |
|---|---|
| unknown | 尚未查询或暂时无法确认 Runtime 状态 |
| not-found | 当前环境未找到可用安装 |
| available | 已找到且通过可用性检查 |
| unsupported | 找到候选项，但版本、环境或操作条件不满足要求 |
| plan-ready | 已获得安装计划，尚未执行任何安装更改 |
| installing | 用户已发起安装，正在处理 |
| install-failed | 安装未能完成，或安装后检查仍未确认可用 |
| update-available | 已确认有可用更新 |
| updating | 用户已发起更新，正在处理 |
| current | 检查结果表明已是可用的当前版本 |
| update-failed | 更新失败，或更新后版本仍不满足要求 |

主要流转：unknown → not-found / available / unsupported；not-found → plan-ready → installing → available / install-failed；available → update-available / current；update-available → updating → available / update-failed。unsupported 可在用户调整环境或选择正确版本后重新检查。install-failed、update-failed 可由用户查看原因后再次发起操作。

## 边界与异常

- 安装计划是预览，不代表安装已执行，也不应改变用户安装或配置。
- 某些 Runtime 只能提供厂商安装步骤，不能由 OAR 直接安装。
- 安装程序退出成功不等于 Runtime 已可用；安装后检查结果才是用户应看到的最终状态。
- 更新行为依赖 Runtime 自身的更新支持，不能假定所有适配器均支持自动更新。
- 版本信息缺失、检查超时、环境条件不满足和不支持的版本必须与 not-found 区分。
- 不得默认覆盖用户已安装的其他版本或发布线。

## 验收标准

- 用户可以识别每个 Runtime 的安装情况和当前版本（若可读取）。
- 未安装、可用、版本不支持和无法确认状态能够区分。
- 用户在安装前可以查看计划；未确认前不会发生安装更改。
- 安装后只有重新检查可用才显示成功。
- 用户可查看更新检查结果，并在确认后执行更新。
- 对无法自动安装或更新的情况，系统提供清晰原因和厂商指引。
- 不支持的操作不会被静默跳过或假报成功。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-01](../../observations/2026/2026-12-07-oar-identity.md)、[OBS-20261207-OAR-02](../../observations/2026/2026-12-07-oar-runtime-setup.md)。
- 官方来源：[Runtime install](https://github.com/botiverse/oar/blob/main/docs/spec/install.md)、[Runtime update](https://github.com/botiverse/oar/blob/main/docs/spec/update.md)。
- 本规格描述 OAR 有文档依据的 Runtime 安装与更新能力；各适配器支持范围仍需按版本核对。
