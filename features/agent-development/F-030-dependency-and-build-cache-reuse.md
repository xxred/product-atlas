---
id: F-030
title: 依赖与构建缓存复用
status: captured
maturity: proposal
category: agent-development
---

# F-030 依赖与构建缓存复用

## 用户价值

多个 Agent 并行开发时，可以复用不需要重复下载或重新计算的资源，减少磁盘占用、网络下载和重复构建，同时确保复用结果与当前代码及环境相符。

## 问题

每个工作树都可能重新还原 NuGet、npm 等依赖，生成重复的构建产物。若所有内容都按工作树复制，会浪费磁盘；若不加区分地共享可变产物，又可能导致文件覆盖、缓存污染或错误复用旧构建结果。

## 角色与前置条件

- **角色**：开发者、项目负责人、执行 Agent、环境管理员。
- **前置条件**：项目及执行环境已登记；系统可以识别当前任务使用的依赖和构建结果。
- 用户可以查看缓存占用与复用策略，并按权限清理不再需要的缓存。

## 缓存类型

| 类型 | 用户理解 | 典型内容 | 复用原则 |
|---|---|---|---|
| 依赖缓存 | 已下载的依赖可供多个工作区使用 | NuGet、npm、Python、Go 等依赖包 | 在兼容的项目、工具链和权限范围内复用 |
| 工具与环境缓存 | 相同的基础工具不必重复准备 | SDK、运行时和基础环境 | 环境定义一致时复用 |
| 构建与测试结果缓存 | 相同输入的计算结果可再次使用 | 编译输出、测试结果、静态分析结果 | 代码、依赖、配置和执行条件相符时复用 |
| 任务交付产物 | 本次任务生成、需要检查或交付的文件 | 报告、安装包、测试报告、预览产物 | 按任务保留，不与通用缓存混为一类 |

## 主流程

1. Agent 执行依赖还原或构建前，系统展示当前任务可使用的缓存范围。
2. 若存在兼容缓存，系统复用已有资源，并在用户可见的执行记录中标记命中或复用。
3. 若缓存不存在或不兼容，系统正常获取依赖或执行构建，并将可复用结果纳入缓存。
4. 用户可以查看不同缓存类型的占用、最近使用情况和适用范围。
5. 用户可以按项目、环境或其他可见范围清理缓存；清理前系统说明后续可能需要重新下载或构建。
6. 任务结束时，系统分别处理工作区、任务交付产物和可回收缓存，不因删除工作区而误删仍被其他任务使用的共享资源。

## 状态变化

缓存项状态：available、miss、hit、invalid、evictable、deleting、deleted、failed。任务级构建结果状态：not-cached、running、cached、restored、invalidated。输入变化时，相关构建结果应标记为 invalidated，而不是继续当作有效结果。

## 边界与异常

- 依赖下载缓存、构建结果缓存和任务交付产物必须有不同的可见含义及清理规则。
- 缓存复用必须考虑工具链、依赖版本、项目配置和任务输入；条件不一致或无法确认时，不应把旧构建结果当成有效结果。
- 缓存不可用或失效时，任务应能明确退回正常下载或构建流程，并显示额外耗时原因。
- 共享缓存不得让不同用户或不同权限范围的私有依赖和凭据互相可见。
- 并行任务可以复用安全的只读依赖资源；同一项目的可变构建输出不能在没有隔离和一致性保证时互相覆盖。
- 对 .NET 项目，应区分全局包缓存与项目内的还原目录。NuGet 官方文档说明 PackageReference 默认使用用户级 global-packages；packages.config 使用独立解决方案包目录。并行还原共用全局缓存时还需要一致的临时锁目录配置，不能只共享包目录后忽略协调要求。

## 验收标准

- 用户可以识别依赖缓存、环境缓存、构建结果和交付产物的区别。
- 多个兼容工作区可以复用相同依赖，而无需重复下载全部已存在的包。
- 构建结果只有在相关输入一致时才可复用；输入变化后会失效。
- 用户能查看缓存命中、失效、占用和清理结果。
- 清理某个工作区不会误删其他活动任务仍需要的共享缓存。
- 缓存不可用时任务能继续执行，并明确告知用户正在重新下载或构建。
- 私有依赖和凭据不会因缓存共享而越权暴露。

## 证据与说明

- NuGet：PackageReference 默认使用用户级 global-packages；多个并行还原需正确共享临时协调目录。[Managing global packages and cache folders](https://learn.microsoft.com/en-us/nuget/consume-packages/managing-the-global-packages-and-cache-folders)。
- Docker BuildKit：支持持续复用的 Cache Mount 和外部构建缓存，并提醒包管理器对并发访问的要求。[Optimize cache usage in builds](https://docs.docker.com/build/cache/optimize/)。
- Nx：按任务输入判断结果是否可复用，并恢复终端输出和声明的产物文件；远程缓存可供开发者与 CI 共享。[Remote caching](https://nx.dev/docs/features/ci-features/remote-cache)。
- LoopForge：提供按 Run 隔离的依赖缓存及按环境定义复用的基础镜像缓存；当前已检查的依赖缓存环境变量未包含 NuGet。[Dependency cache](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_dependency_cache.go)、[Image cache](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_image_cache.go)。

## 相关功能

- [F-029 项目环境模板与预构建](F-029-project-environment-profiles-and-prebuilds.md)
- [F-032 开发环境生命周期与恢复](F-032-development-environment-lifecycle.md)
- [F-033 开发资源观测与故障诊断](F-033-development-resource-observability-and-diagnostics.md)
