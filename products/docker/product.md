---
id: P-DOCKER
name: Docker
status: captured
category: developer-tooling
---

# Docker

## 定位

Docker 提供容器化应用构建和运行能力。Docker Compose 用于定义和运行多服务应用，BuildKit 提供构建缓存能力。它们为多份开发环境隔离、服务网络和依赖缓存提供底层产品能力。

## 官方入口

- Docker Docs：[Docker documentation](https://docs.docker.com/)
- Compose 网络：[Networking in Compose](https://docs.docker.com/compose/how-tos/networking)
- Compose 项目名：[Specify a project name](https://docs.docker.com/compose/how-tos/project-name/)
- BuildKit 缓存：[Optimize cache usage in builds](https://docs.docker.com/build/cache/optimize/)

## 平台与版本

- 产品形态：容器引擎、Compose 多服务管理和镜像构建工具。
- 当前核对日期：2026-12-15。
- Compose、BuildKit 与宿主容器运行时的可用性取决于安装的 Docker 组件和环境。

## 主要能力范围

- 使用 Compose 项目名区分同一应用的多份运行副本。
- 为 Compose 项目建立默认网络，并通过服务名发现同一网络中的服务。
- 区分容器内部端口和映射到宿主机的端口。
- 通过 BuildKit 缓存层、缓存挂载和外部缓存复用构建资源。

## 能力边界

- Compose 项目隔离不会自动避免重复宿主机端口映射的冲突；相同主机端口仍需单独处理。
- Docker 与 Compose 本身不是 Agent 任务管理、代码工作区交接或用户级交付平台。

## 关联观察

- [2026-12-15 Docker Compose 与 BuildKit 观察](../../observations/2026/2026-12-15-docker-development-resources.md)

## 关联功能

- [F-027 隔离执行环境](../../features/agent-development/F-027-isolated-execution-environments.md)
- [F-030 依赖与构建缓存复用](../../features/agent-development/F-030-dependency-and-build-cache-reuse.md)
- [F-031 开发服务管理与预览访问](../../features/agent-development/F-031-development-service-management-and-preview.md)
