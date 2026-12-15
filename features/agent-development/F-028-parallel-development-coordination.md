---
id: F-028
title: 并行开发协作与变更整合
status: captured
maturity: proposal
category: agent-development
---

# F-028 并行开发协作与变更整合

## 用户价值

用户可以将一个项目拆分给多个 Agent 并行开发，并持续了解每项工作由谁负责、在哪个工作区修改、是否完成，以及如何整合到目标分支，避免并行开发变成多个互不知情的代码副本。

## 问题

并行任务可能同时修改相同文件、依赖相同的未完成变更，或基于过期的代码版本开始工作。仅显示多个 Agent 正在运行，无法帮助用户判断变更是否可独立合并、是否发生冲突以及最终结果是否已整合。

## 角色与前置条件

- **角色**：项目负责人、任务负责人、主 Agent、协作 Agent。
- **前置条件**：存在一个可分解的项目任务；各子任务有明确目标、工作范围和负责人。
- 对需要独立修改代码的子任务，已关联独立工作区或独立变更范围。

## 主流程

1. 用户将开发任务拆分为若干子任务，并为每个子任务指定目标、负责人、工作范围及依赖关系。
2. 系统展示并行任务清单，至少呈现 Agent、工作区、分支、任务状态和最近变更。
3. Agent 在各自工作区内独立开发；主任务页面汇总各子任务进展，不将子任务的运行状态误认为代码已整合。
4. 当子任务完成时，系统展示变更摘要、测试结果和待解决事项，并标记为“待整合”。
5. 用户或负责 Agent 选择整合顺序；若变更与目标版本或其他任务存在冲突，系统展示冲突涉及的任务和变更范围。
6. 冲突解决并通过约定检查后，子任务标记为已整合；失败或放弃的变更保留明确的处置状态。

## 协作状态

| 状态 | 含义 |
|---|---|
| planned | 已规划，尚未开始 |
| assigned | 已指定 Agent 和工作范围 |
| running | 正在独立开发 |
| blocked | 受依赖、权限或冲突阻塞 |
| ready-to-integrate | 已完成开发，等待整合 |
| conflict | 与其他变更存在冲突 |
| integrating | 正在整合和验证 |
| integrated | 变更已进入目标版本 |
| abandoned | 用户决定不再采用 |

状态流转：planned → assigned → running → blocked / ready-to-integrate；ready-to-integrate → conflict / integrating；conflict → integrating / blocked / abandoned；integrating → integrated / conflict / blocked。任务完成不等于 integrated。

## 边界与异常

- 对同一文件或同一共享资源存在写入重叠时，应提示负责人；系统不得把并行执行成功等同于变更可无冲突合并。
- 子任务依赖其他子任务的未整合代码时，应明确标记依赖关系及所使用的版本。
- 任务完成但未整合时，主任务不得显示为“全部交付”。
- 发生冲突时，系统可以展示文件和变更范围等可核验信息，不得伪造已自动解决。
- 用户可以选择串行执行存在强依赖或高冲突风险的子任务。
- 对只读分析、文档研究等不修改同一代码空间的工作，不必强制创建独立代码工作区。

## 验收标准

- 用户可以查看主任务与所有并行子任务的关系、负责人、工作区和状态。
- 多个独立修改任务可以分别保留自己的变更。
- 任务完成和代码整合是两个可区分的状态。
- 系统能指出已知的变更冲突或依赖关系，并提供可验证的冲突状态。
- 用户可以决定整合顺序，必要时将部分任务改为串行。
- 最终交付状态只在所需变更整合并完成约定验证后成立。

## 证据与说明

- LoopForge：LOOP 支持并行分支和分支汇合；[Conditional routing and branch joins](https://github.com/Tencent/LoopForge/blob/main/docs/sop-conditional-routing.md)。
- LoopForge：同一 Run 的就绪分支可以并行执行，并共享该 Run 的工作区；[Architecture](https://github.com/Tencent/LoopForge/blob/main/docs/architecture.md)。
- 本 Feature 是用户可见协作能力的抽象，不规定分支命名、合并算法或底层任务调度方式。

## 相关功能

- [F-026 Agent 开发工作区管理](F-026-agent-development-workspace-management.md)
- [F-027 隔离执行环境](F-027-isolated-execution-environments.md)
- [F-013 Agent 任务执行过程与记录](../agent-integration/F-013-run-execution-history.md)
- [F-015 Agent 任务委托与协作](../agent-integration/F-015-agent-delegation.md)
