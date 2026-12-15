---
id: OBS-20261215-CODESPACES-01
product: github-codespaces
observed_at: 2026-12-15
status: captured
verification: official-docs-reviewed
source_url: https://docs.github.com/en/codespaces/prebuilding-your-codespaces
---

# GitHub Codespaces — 预构建与端口转发

## 来源支持的事实

- Codespaces 支持为指定分支和区域配置预构建，以缩短大型或复杂仓库的 Codespace 创建时间。
- 预构建可配置为在仓库发生推送变更时自动更新。
- Codespace 可以自动转发终端输出中出现的 localhost URL，也允许用户手动转发端口。
- 用户可以配置自动转发端口，并为转发端口添加标签。
- 转发端口支持私有、组织可见和公开等可见性；组织策略和账户计划会限制可选范围。
- 用户可以停止、重新启动或重建 Codespace。

## 观察步骤与环境

- 观察日期：2026-12-15。
- 查阅 GitHub 官方预构建、端口转发和 Codespaces 开发指南。
- 本次未使用 GitHub Codespaces 账户执行预构建、转发或公开分享测试。

## 可见行为

用户可以在端口面板查看运行服务、添加端口、复制访问地址、设置标签和访问范围。终端中输出的本地服务地址可以自动转换为可点击的访问入口。

## 局限与待验证项

- 预构建能力受账户计划、组织策略和仓库权限影响。
- 端口可见性并非所有账户都能使用全部选项。
- Codespaces 是托管开发环境，不直接提供通用多 Agent 任务拆分、工作区冲突协调和代码整合流程。

## 来源

- [Prebuilding your codespaces](https://docs.github.com/en/codespaces/prebuilding-your-codespaces)
- [Forwarding ports in your codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)
- [Developing in a codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace)
