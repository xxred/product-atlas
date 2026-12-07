---
id: F-020
title: Runtime 模型发现与执行选项选择
status: captured
maturity: initial
category: agent-runtime
---

# F-020 Runtime 模型发现与执行选项选择

## 用户价值

开发者和工作台用户可以知道某个 Runtime 在当前安装、账户和项目条件下实际能运行哪些模型，以及每个模型支持哪些执行选项，避免选中不可用模型或误以为不同 Runtime 的设置完全一致。

## 问题

模型可用性不仅取决于 Runtime 名称，还可能受到安装版本、登录状态、账户计划和项目配置影响。静态模型列表会误导用户；不支持的推理强度或服务档位若被悄悄忽略，也会造成结果不可预期。

## 角色与前置条件

- **角色**：开发者、Agent 工作区用户。
- **前置条件**：目标 Runtime 已被识别；查询模型所需的安装和账户条件可用。
- 选择模型和执行选项发生在会话启动或下一轮执行的配置阶段。

## 主流程

1. 用户选择 Runtime 并请求查看当前可运行模型。
2. 系统展示可运行模型及可读取的默认标记、推理强度和服务档位。
3. 用户选择模型；如需调整推理强度或服务档位，只能从该模型和 Runtime 实际支持的选项中选择。
4. 用户启动会话时，系统将选择结果反馈为实际生效的模型及选项；不能只显示用户曾经选择的值。
5. 若 Runtime 不支持用户请求的选项，系统在会话打开前明确拒绝，并说明不支持的原因。
6. 用户调整为受支持的选项后重新发起会话。

## 状态变化

| 状态 | 含义 |
|---|---|
| not-queried | 尚未读取可运行模型 |
| loading | 正在查询当前 Runtime 的模型 |
| available | 已取得可运行模型列表 |
| unavailable | 查询不受支持、失败或无法取得当前状态 |
| selected | 用户选择了模型及其支持的执行选项 |
| opening | 正在按选项打开会话 |
| applied | Runtime 已确认实际使用的模型和选项 |
| rejected | Runtime 拒绝所选模型或选项，未能按请求打开会话 |

主要流转：not-queried → loading → available / unavailable；available → selected → opening → applied / rejected；rejected → selected（用户调整选择后）。列表为空应与 unavailable 区分：只有查询成功且结果确实为空时才显示空列表。

## 边界与异常

- 模型列表是当前环境快照，不是所有账户、地区或版本的全局模型目录。
- 某个模型被 Runtime 列出，不必然表示当前账户可立即使用；如果列表明确标出禁用原因，应向用户展示。
- 推理强度和服务档位不是跨 Runtime 的统一固定集合。
- 不支持的参数必须拒绝并说明原因，不应静默降级到默认值。
- 查询失败、未登录和无可运行模型必须分别反馈。
- 会话实际使用值应以 Runtime 返回信息为准，不应回显用户请求值冒充生效值。

## 验收标准

- 用户能查看当前 Runtime 及账户条件下的模型清单。
- 每项模型的默认值和可选执行档位（若 Runtime 提供）清楚可见。
- 用户不能把一个 Runtime 的选项误套用到另一个 Runtime。
- 未支持的模型或选项会在开始前得到明确拒绝。
- 会话打开后，用户能看到实际生效的模型和执行选项（若 Runtime 提供）。
- 查询不支持与成功返回空列表有清晰区别。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-02](../../observations/2026/2026-12-07-oar-runtime-setup.md)。
- 官方来源：[OAR README](https://github.com/botiverse/oar/blob/main/README.md)、[Runtime matrix](https://github.com/botiverse/oar/blob/main/docs/spec/runtime-matrix.md)、[Model request](https://github.com/botiverse/oar/blob/main/docs/spec/model-request.md)。
- 本规格只覆盖模型发现和执行选项，不包含模型提供商采购、计费设置或任意 API 密钥管理。
