---
id: F-023
title: Runtime 能力清单发现
status: captured
maturity: initial
category: agent-runtime
---

# F-023 Runtime 能力清单发现

## 用户价值

开发者能够在执行任务前了解指定 Runtime 在当前项目环境中配置了哪些 Skills、Commands、MCP Servers 和 Tools，从而判断是否具备任务所需能力，并发现配置缺失或连接异常。

## 问题

不同项目目录和 Runtime 可能加载不同的本地能力。若宿主把全局配置当作项目当前配置，或把“不支持查询”显示为空列表，用户会误判 Agent 实际能够使用的能力。

## 角色与前置条件

- **角色**：Agent 工作区开发者、项目维护者、负责 Runtime 配置的用户。
- **前置条件**：已选择 Runtime 和目标工作目录；该 Runtime 支持相应清单查询。
- 清单查询可在会话执行前单独进行，不要求先向 Agent 发送提示。

## 主流程

1. 用户选择 Runtime 与需要检查的工作目录。
2. 用户选择查看 Skills、Commands、MCP Servers 或 Tools。
3. 系统查询该 Runtime 在指定目录下可发现的清单。
4. 系统展示条目、状态及查询完整性；如结果只有部分数据，明确标注 partial。
5. 用户根据结果调整项目配置，或切换到具备所需能力的 Runtime。
6. 对清单不支持或读取失败的情况，显示相应原因，不显示为“没有任何能力”。

## 状态变化

| 状态 | 含义 |
|---|---|
| not-requested | 尚未查询 |
| querying | 正在读取所选类别清单 |
| complete | 查询成功，返回完整结果；可能是非空，也可能确实为空 |
| partial | 已取得部分条目，但覆盖范围不完整 |
| unsupported | Runtime 不支持该类查询 |
| failed | 查询发生错误，无法获得有效结果 |

主要流转：not-requested → querying → complete / partial / unsupported / failed。用户可在修正环境、目录或连接状态后重新查询；partial 和 failed 不得直接转成“完整空列表”。

## 边界与异常

- 清单面向所选工作目录和 Runtime 配置，不代表所有会话或所有项目都使用同一组能力。
- 清单查询独立于当前执行会话，不应将它描述为当前 Agent 在某次任务中实际调用过的工具记录。
- MCP Server 配置存在，不保证它当前已连接或可调用；启用、加载、认证和连接是不同状态。
- partial 表示覆盖范围不完整；不能将已返回的部分条目当作完整目录。
- unsupported 与 complete-empty 必须区分。
- 某些查询会触发 Runtime 自身的启动或配置读取行为，用户应在可信工作目录下执行。

## 验收标准

- 用户可以分别查看 Skills、Commands、MCP Servers 和 Tools。
- 查询明确关联 Runtime 和工作目录。
- 完整空清单、部分清单、不支持和失败状态可区分。
- 用户不会把配置存在误认为服务当前可连接。
- 产品不会把目录查询结果宣称为某次任务的真实工具调用记录。
- 查询失败时能看到可采取的下一步，而不是无解释地显示空状态。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-04](../../observations/2026/2026-12-07-oar-extensions.md)。
- 官方来源：[Inventory](https://github.com/botiverse/oar/blob/main/docs/spec/inventory.md)、[CLI inventory](https://github.com/botiverse/oar/tree/main/packages/cli)。
