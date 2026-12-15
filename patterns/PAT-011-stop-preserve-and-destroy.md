---
id: PAT-011
title: 停止、保留与销毁分离
status: captured
---

# PAT-011 停止、保留与销毁分离

## 定义

把释放运行资源、保留工作内容、保存恢复点和彻底销毁作为不同的用户操作，让用户理解每项操作会保留什么、释放什么以及是否可恢复。

## 解决的问题

用户为了降低资源占用而停止环境时，通常仍希望保留代码、任务进度和交付物。如果停止、清理和删除采用相同语义，容易造成工作丢失，或导致不需要的资源长期存留。

## 交互规则

- Stop：停止活动进程或计算资源，明确显示仍然保留的工作内容。
- Checkpoint：明确说明保存了哪些可恢复内容，以及是否可以恢复。
- Archive：保留历史记录或工作内容，不继续占用活动运行资源。
- Destroy：说明不可恢复的工作内容和附属资源，并在执行前确认。
- 缓存、工作区、运行环境和交付产物有独立的保留期限与清理状态。
- 自动停止和自动销毁使用不同策略，提前告知触发条件和后果。

## 适用边界

停止不保证所有外部服务或独立资源同时停止；检查点不保证保存进程内存或所有外部数据。产品必须说明实际保留范围。

## 关联功能

F-026、F-030、F-032、F-033

## 来源

- Coder [Workspace lifecycle](https://coder.com/docs/workspaces/workspace-lifecycle)
- DevPod [Auto-inactivity timeout](https://devpod.sh/docs/developing-in-workspaces/inactivity-timeout)
- LoopForge [Workspace cleanup](https://github.com/Tencent/LoopForge/blob/main/internal/engine/workspace_cleanup.go)
