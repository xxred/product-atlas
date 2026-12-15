---
id: F-029
title: 项目环境模板与预构建
status: captured
maturity: proposal
category: agent-development
---

# F-029 项目环境模板与预构建

## 用户价值

用户可以为项目定义可重复使用的开发环境，并在启动 Agent 任务前复用已准备好的环境，减少重复安装工具、初始化依赖和等待环境就绪的时间。

## 问题

并行 Agent 经常为同一项目重复安装相同 SDK、运行时、系统工具和项目依赖。环境由 Agent 临时决定时，不同任务可能使用不同版本或缺少必要工具，导致结果不可重复。

## 角色与前置条件

- **角色**：项目负责人、开发者、环境管理员、执行 Agent。
- **前置条件**：项目已登记；用户可以查看或选择项目可用的环境模板。
- 项目可以有默认模板，也可以按任务类型提供多个模板，例如后端开发、前端开发、集成测试。

## 主流程

1. 用户在项目中查看可用环境模板及其适用范围。
2. 用户创建模板或选择已有模板，确认操作系统、工具链、项目初始化步骤、环境变量说明和可用服务。
3. 用户启动任务时选择环境模板；系统展示本次将使用的模板版本和已知兼容限制。
4. 系统执行环境准备，并逐项反馈工具安装、项目初始化和依赖准备状态。
5. 同一模板已有可复用的预构建环境时，系统提示将复用预构建结果；否则执行完整准备。
6. 模板变更后，用户可以查看哪些现有环境仍使用旧版本，并选择更新、重建或暂时保留。

## 状态变化

模板状态：draft、available、deprecated。环境准备状态：not-prepared、preparing、ready、partially-ready、failed、outdated。模板变更后，依赖该模板的环境可以标记为 outdated；用户确认更新后重新准备。

## 边界与异常

- 环境模板描述的是开发者可用环境及其准备步骤，不等同于工作区代码或 Agent 任务本身。
- 预构建只代表环境已提前准备，不代表当前任务的代码已经构建成功或测试通过。
- 模板缺少必要工具、初始化步骤失败或环境版本不兼容时，应显示具体失败步骤，不得只显示“环境不可用”。
- 不同操作系统和执行位置可能支持不同工具和项目依赖；模板应显示实际适用范围。
- 更新模板不应无提示覆盖正在使用中的环境；用户需要知道更新对现有任务的影响。

## 验收标准

- 用户可以查看、选择和识别项目环境模板。
- 新任务可以复用项目默认模板，必要时显式选择其他模板。
- 环境准备过程有步骤状态和失败原因。
- 预构建可用时，用户能区分复用预构建和重新初始化。
- 模板更新后，受影响环境会显示过期状态和处理选项。
- 环境准备完成不被误显示为代码构建、测试或验收完成。

## 证据与说明

- DevPod：以 Dev Container 描述开发环境，并支持本地、远程和云端不同 Provider；支持预构建和闲置自动停止。[What is DevPod?](https://devpod.sh/docs/what-is-devpod)。
- GitHub Codespaces：可针对指定分支和区域预构建 Codespace，以缩短创建时间。[Prebuilding your codespaces](https://docs.github.com/en/codespaces/prebuilding-your-codespaces)。
- LoopForge：工作区准备有步骤状态，并可判断既有准备结果是否仍可复用。[Workspace preparation](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/workspace_preparation.go)。
- 本 Feature 归纳环境定义与提前准备的用户能力，不要求采用某一种环境描述格式。

## 相关功能

- [F-027 隔离执行环境](F-027-isolated-execution-environments.md)
- [F-030 依赖与构建缓存复用](F-030-dependency-and-build-cache-reuse.md)
- [F-032 开发环境生命周期与恢复](F-032-development-environment-lifecycle.md)
