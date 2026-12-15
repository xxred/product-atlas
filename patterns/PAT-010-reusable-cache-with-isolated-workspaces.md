---
id: PAT-010
title: 工作区隔离与缓存分层复用
status: captured
---

# PAT-010 工作区隔离与缓存分层复用

## 定义

代码工作区与可复用资源分开管理。工作区保留任务自己的代码变更；依赖下载、基础工具、构建任务结果等按适用范围共享或复用，并且各自拥有独立的有效性和清理规则。

## 解决的问题

为每个 Agent 建立独立工作区可以降低代码写入冲突，但如果所有下载包、工具链和构建结果都随工作区重复复制，磁盘和网络成本会快速增加。反过来，无差别共享可变构建产物又可能污染其他任务。

## 交互规则

- 用户能识别代码工作区、依赖缓存、环境缓存、构建结果和正式交付产物的区别。
- 依赖类缓存按兼容范围复用；构建结果只有在输入条件满足时复用。
- 任务独有的代码修改和交付物仍保持与任务关联。
- 清理一个工作区时，不应自动清理仍被其他任务使用的共享缓存。
- 缓存命中、失效、清理和重新生成应有可见反馈。

## 适用边界

缓存不等于备份，不能作为唯一交付存储。无法确认输入、权限或环境兼容性时，应重新执行而不是冒险复用旧结果。

## 关联功能

F-026、F-029、F-030、F-032

## 来源

- LoopForge [Dependency cache](https://github.com/Tencent/LoopForge/blob/main/internal/runtime/sandbox_dependency_cache.go)
- Docker BuildKit [Cache mounts and external cache](https://docs.docker.com/build/cache/optimize/)
- Nx [Remote caching](https://nx.dev/docs/features/ci-features/remote-cache)
- NuGet [Global packages and cache folders](https://learn.microsoft.com/en-us/nuget/consume-packages/managing-the-global-packages-and-cache-folders)
