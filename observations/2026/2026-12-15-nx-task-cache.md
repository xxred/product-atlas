---
id: OBS-20261215-NX-01
product: nx
observed_at: 2026-12-15
status: captured
verification: official-docs-reviewed
source_url: https://nx.dev/docs/features/ci-features/remote-cache
---

# Nx — 任务计算缓存与远程结果复用

## 来源支持的事实

- Nx 在运行可缓存任务前，根据任务输入计算摘要；输入相同的任务可以复用之前的计算结果。
- 缓存结果包含终端输出和任务声明的产物文件；命中缓存时可以恢复这些产物而不重新运行任务。
- Nx 支持本地缓存和远程缓存；远程缓存可以在开发者机器与 CI 之间共享任务结果。
- 任务输入决定缓存是否有效，任务输出定义哪些文件可以被恢复。
- Nx 文档提醒输入定义不完整可能导致过时缓存命中，输出定义不完整可能导致需要的文件没有被恢复。

## 观察步骤与环境

- 观察日期：2026-12-15。
- 查阅 Nx 官方 Remote caching、Cache task results 和 Inputs 文档。
- 本次未在实际 Monorepo 中配置 Nx Cloud 或执行跨机器缓存测试。

## 可见行为

用户可以看到任务是否复用缓存结果；缓存命中时，终端输出及声明产物被恢复。不同机器和 CI 可以复用同一任务结果。

## 局限与待验证项

- Nx 任务计算缓存不等于 NuGet、npm 等依赖下载缓存。
- 缓存正确性依赖任务输入和输出定义；不适合不声明边界且存在不可见外部副作用的任意脚本。
- 远程缓存的权限和可用性依赖 Nx Cloud 或实际配置的缓存服务。

## 来源

- [Remote caching](https://nx.dev/docs/features/ci-features/remote-cache)
- [Cache task results](https://nx.dev/docs/features/cache-task-results)
- [Inputs](https://nx.dev/docs/reference/inputs)
