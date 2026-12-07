---
id: F-024
title: Runtime Agent 配置表单
status: captured
maturity: initial
category: agent-runtime
---

# F-024 Runtime Agent 配置表单

## 用户价值

宿主应用能够展示特定 Runtime 声明的 Agent 创建或会话配置项，让用户以表单方式选择模型及其他受支持选项，而不必为每个 Runtime 都猜测配置项和字段含义。

## 问题

Runtime 的配置选项并不统一。宿主若自行假设所有 Runtime 都有相同配置字段，就可能展示无效选项、漏掉必填项，或把一个 Runtime 的字段错误地应用到另一个 Runtime。

## 角色与前置条件

- **角色**：集成 OAR 的工作台开发者、创建或配置 Agent 的用户。
- **前置条件**：目标 Runtime 已提供受支持的配置表单；宿主能够将字段呈现为用户可理解的控件。
- 只有真实存在的表单才可展示，不应为了统一界面而虚构表单。

## 主流程

1. 用户选择 Runtime，并进入创建或配置流程。
2. 宿主检查该 Runtime 是否有可用表单描述。
3. 如果有，宿主展示表单字段、可选值、默认值和校验提示。
4. 用户填写或选择设置，表单对必填项和值域进行校验。
5. 用户提交配置；宿主根据提交结果反馈成功或具体错误。
6. 如果 Runtime 未提供表单，宿主显示该 Runtime 暂不支持此表单体验，并使用经过确认的替代方式；不可展示空白表单冒充支持。

## 状态变化

| 状态 | 含义 |
|---|---|
| checking | 正在检查 Runtime 是否提供配置表单 |
| form-available | 已取得可呈现的表单描述 |
| form-unavailable | 当前 Runtime 没有已交付或可读取的表单 |
| editing | 用户正在填写表单 |
| invalid | 当前输入未通过表单校验 |
| submitting | 用户已提交配置，正在处理 |
| accepted | Runtime 接受配置 |
| rejected | 配置未被接受，需显示原因 |

主要流转：checking → form-available / form-unavailable；form-available → editing → invalid / submitting；invalid → editing；submitting → accepted / rejected；rejected → editing。

## 边界与异常

- 官方文档明确该能力只部分交付：当前文档记录 Grok 有已交付表单；机器能力报告仍为草案，Codex 和 Pi 等尚未完成迁移。
- 不能将表单能力宣称为所有 Runtime 的通用配置向导。
- 表单未提供不代表 Runtime 不可运行；只能说明 OAR 没有该 Runtime 的表单体验。
- 宿主应按 Runtime 提供的实际字段和校验规则展示，不推断未声明的选项。
- 用户提交被拒绝时，应保留已输入内容并显示原因（若可读取）。

## 验收标准

- 用户可以识别当前 Runtime 是否支持 OAR 配置表单。
- 只有取得真实表单描述时才展示表单。
- 字段标签、默认值、可选项和校验提示不由宿主凭空补造。
- 缺少表单与表单加载失败能够区分。
- 用户提交配置后能看到接受或拒绝的明确反馈。
- 产品不会把 Grok 的已有表单能力扩大宣传为所有 Runtime 都支持。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-04](../../observations/2026/2026-12-07-oar-extensions.md)。
- 官方来源：[Config forms](https://github.com/botiverse/oar/blob/main/docs/spec/config-form.md)。
- 能力交付范围有限；本 Feature 记录的是已出现的产品能力及其适用边界，具体 Runtime 支持状态应随官方文档更新。
