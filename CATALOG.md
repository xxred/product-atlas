# ProductAtlas 目录

## 产品
- [ChatGPT](products/chatgpt/product.md)
- [Claude](products/claude/product.md)
- [Gemini](products/gemini/product.md)
- [Microsoft Copilot](products/microsoft-copilot/product.md)
- [Perplexity](products/perplexity/product.md)
- [Grok](products/grok/product.md)
- [Kimi](products/kimi/product.md)
- [Cursor](products/cursor/product.md)
- [OpenAgentRuntime (OAR)](products/oar/product.md)
- [LoopForge](products/loopforge/product.md)
- [DevPod](products/devpod/product.md)
- [Coder](products/coder/product.md)
- [GitHub Codespaces](products/github-codespaces/product.md)
- [Docker](products/docker/product.md)
- [Nx](products/nx/product.md)

## 功能规格
- [AI 助手与聊天界面](features/ai-assistant/README.md)（F-001 至 F-010）
- [消息渠道中的 Agent 任务交互](features/agent-integration/README.md)（F-011 至 F-017）
- [Coding Agent Runtime 集成与控制](features/agent-runtime/README.md)（F-018 至 F-025）
- [Agent 开发执行环境](features/agent-development/README.md)（F-026 至 F-033）

## 产品观察
- [2026 年 12 月 3 日：ChatGPT](observations/2026/2026-12-03-chatgpt.md)
- [2026 年 12 月 3 日：Claude](observations/2026/2026-12-03-claude.md)
- [2026 年 12 月 3 日：Cursor](observations/2026/2026-12-03-cursor.md)
- [2026 年 12 月 3 日：Gemini](observations/2026/2026-12-03-gemini.md)
- [2026 年 12 月 3 日：Grok](observations/2026/2026-12-03-grok.md)
- [2026 年 12 月 3 日：Kimi](observations/2026/2026-12-03-kimi.md)
- [2026 年 12 月 3 日：Microsoft Copilot](observations/2026/2026-12-03-microsoft-copilot.md)
- [2026 年 12 月 3 日：Perplexity](observations/2026/2026-12-03-perplexity.md)
- [2026 年 12 月 7 日：OAR 产品身份与范围](observations/2026/2026-12-07-oar-identity.md)
- [2026 年 12 月 7 日：OAR Runtime 安装、账户与模型](observations/2026/2026-12-07-oar-runtime-setup.md)
- [2026 年 12 月 7 日：OAR 会话、控制与执行事件](observations/2026/2026-12-07-oar-session-records.md)
- [2026 年 12 月 7 日：OAR 能力清单、配置与扩展](observations/2026/2026-12-07-oar-extensions.md)
- [2026 年 12 月 15 日：LoopForge 工作区与执行环境](observations/2026/2026-12-15-loopforge-development-workspaces.md)
- [2026 年 12 月 15 日：DevPod 开发环境](observations/2026/2026-12-15-devpod-workspaces.md)
- [2026 年 12 月 15 日：Coder 工作区](observations/2026/2026-12-15-coder-workspaces.md)
- [2026 年 12 月 15 日：GitHub Codespaces](observations/2026/2026-12-15-github-codespaces.md)
- [2026 年 12 月 15 日：Docker Compose 与 BuildKit](observations/2026/2026-12-15-docker-development-resources.md)
- [2026 年 12 月 15 日：Nx 任务缓存](observations/2026/2026-12-15-nx-task-cache.md)

## 交互模式
- [PAT-001 渐进式披露](patterns/PAT-001-progressive-disclosure.md)
- [PAT-002 消息锚点导航](patterns/PAT-002-message-anchor-navigation.md)
- [PAT-003 可展开活动卡片](patterns/PAT-003-expandable-activity-card.md)
- [PAT-004 并列工作区](patterns/PAT-004-side-by-side-workspace.md)
- [PAT-005 从消息分支](patterns/PAT-005-branch-from-message.md)
- [PAT-006 按任务进展触发汇报](patterns/PAT-006-event-driven-task-reporting.md)
- [PAT-007 明确主责与协作关系](patterns/PAT-007-primary-agent-delegation.md)
- [PAT-008 可理解的任务中断与续办](patterns/PAT-008-checkpointed-failure-recovery.md)
- [PAT-009 按执行范围隔离服务与访问入口](patterns/PAT-009-run-scoped-service-access.md)
- [PAT-010 工作区隔离与缓存分层复用](patterns/PAT-010-reusable-cache-with-isolated-workspaces.md)
- [PAT-011 停止、保留与销毁分离](patterns/PAT-011-stop-preserve-and-destroy.md)

## 组合包
- [AI Chat Workspace](kits/ai-chat-workspace/README.md)

## 仓库规范与模板
- [Agent 工作规范](AGENTS.md)
- [贡献指南](CONTRIBUTING.md)
- [产品模板](templates/product.md)
- [观察模板](templates/observation.md)
- [功能模板](templates/feature.md)
- [交互模式模板](templates/pattern.md)
- [组合包模板](templates/kit.md)

## 证据原则

观察记录描述某产品在特定日期可见的行为；功能规格是跨产品抽象，不应将推测写成产品事实。尚未核实的能力必须明确标注 `needs-verification`。功能提案应标记为 proposal，不得误写成现有产品能力。
