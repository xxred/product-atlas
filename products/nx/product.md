---
id: P-NX
name: Nx
status: captured
category: developer-tooling
---

# Nx

## 定位

Nx 是面向软件项目和 Monorepo 的开发工具，提供任务图、受影响项目分析和计算缓存。其缓存能力可以在本机和远程环境之间复用构建、测试等任务结果。

## 官方入口

- 官方文档：[Nx Docs](https://nx.dev/docs)
- 远程缓存：[Remote caching](https://nx.dev/docs/features/ci-features/remote-cache)
- 缓存结果：[Cache task results](https://nx.dev/docs/features/cache-task-results)
- 输入定义：[Inputs](https://nx.dev/docs/reference/inputs)

## 平台与版本

- 产品形态：项目任务运行与缓存工具。
- 当前核对日期：2026-12-15。
- 缓存行为依赖项目声明或实际识别的任务输入和输出。

## 主要能力范围

- 根据任务输入判断是否可以复用既有计算结果。
- 缓存任务终端输出和声明的产物文件。
- 支持本地缓存和跨开发机、CI 的远程缓存。
- 当任务输入未变化时恢复之前的产物，避免重复执行。

## 能力边界

- Nx 的计算缓存不等于通用依赖包缓存，也不负责隔离 Agent 的代码修改和运行服务。
- 缓存正确性依赖输入和输出定义；缺失必要输入可能导致旧结果被错误复用。

## 关联观察

- [2026-12-15 Nx 任务缓存观察](../../observations/2026/2026-12-15-nx-task-cache.md)

## 关联功能

- [F-030 依赖与构建缓存复用](../../features/agent-development/F-030-dependency-and-build-cache-reuse.md)
