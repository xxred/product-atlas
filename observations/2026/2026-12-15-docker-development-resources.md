---
id: OBS-20261215-DOCKER-01
product: docker
observed_at: 2026-12-15
status: captured
verification: official-docs-reviewed
source_url: https://docs.docker.com/compose/how-tos/networking/
---

# Docker — Compose 项目网络与构建缓存

## 来源支持的事实

- Docker Compose 默认会为一个应用项目创建网络，项目内的服务可以通过服务名互相发现和访问。
- Compose 项目名用于区分同一应用的多份运行副本；用户可以显式设置项目名。
- Compose 项目网络中的服务互访使用容器端口；映射到宿主机的端口用于从网络外访问。
- 如果多份项目都将服务映射到相同宿主机端口，仍然需要处理宿主机端口冲突。
- Docker BuildKit 支持构建缓存层、持续缓存挂载和外部缓存；缓存挂载可在多次构建之间复用下载包。
- 官方文档提醒不同包管理器对并行缓存访问有各自要求，不能假定所有缓存都可无条件并发共享。

## 观察步骤与环境

- 观察日期：2026-12-15。
- 查阅 Docker 官方 Compose 网络、项目名称和 Build 缓存优化文档。
- 本次未执行多份 Compose 项目并发启动测试，也未测量 BuildKit 缓存命中率。

## 可见行为

用户可以为同一应用启动多份相互区分的 Compose 项目。每份项目内部通过服务名访问其他服务；若要从宿主机访问，则通过明确的宿主机端口映射。构建过程中可以复用之前的缓存结果。

## 局限与待验证项

- Compose 的项目隔离不会自动消除宿主机端口映射冲突。
- 网络隔离、主机网络模式、外部网络和卷共享都会改变隔离边界。
- BuildKit 缓存适用于构建过程，并不自动等于开发工作区中的运行时依赖缓存或任务交付产物。

## 来源

- [Networking in Compose](https://docs.docker.com/compose/how-tos/networking)
- [Specify a project name](https://docs.docker.com/compose/how-tos/project-name/)
- [Optimize cache usage in builds](https://docs.docker.com/build/cache/optimize/)
