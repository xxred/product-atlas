# ProductAtlas

**产品能力观察与需求知识库**

ProductAtlas 收集公开产品的信息与交互案例，将其沉淀为有来源依据、可复用、可组合的产品功能规格，供产品设计、需求分析和 AI Coding Agent 使用。

> 产品是来源，观察是证据，功能是能力抽象，模式是设计规律，Kit 是可复用的需求组合。

## 在线知识库

- 在线阅读：[ProductAtlas 文档站](https://xxred.github.io/product-atlas/)
- 源码仓库：[xxred/product-atlas](https://github.com/xxred/product-atlas)

文档站由主分支自动构建和发布，源 Markdown 仍以本仓库为唯一维护位置。

## 目标

- 持续观察 AI 助手、企业软件、协作工具、开发工具和其他数字产品。
- 记录产品功能、交互方式、版本变化及公开证据。
- 将同一能力在不同产品中的实现关联起来，避免按产品重复堆积文档。
- 把经过整理的功能规格组合成可直接评估、裁剪和实施的需求方案。
- 让知识库同时适合人阅读和 Agent 检索、更新、生成需求。

## 内容模型

| 实体 | 目录 | 说明 |
|---|---|---|
| Product | `products/` | 产品档案：定位、平台、官方入口、文档和更新渠道 |
| Observation | `observations/` | 某个时间点观察到的产品能力、变化和证据 |
| Feature | `features/` | 独立的用户能力及其需求规格、边界和验收标准 |
| Pattern | `patterns/` | 可跨产品复用的交互与设计模式 |
| Kit | `kits/` | 面向具体场景组合的一组功能规格 |

一个产品可以关联多个功能，一个功能也可以关联多个产品观察。观察记录保留历史事实，功能规格表达抽象后的需求，不互相替代。

## 从哪里开始

- [产品目录](CATALOG.md)
- [AI 聊天界面功能目录](features/ai-assistant/README.md)
- [消息渠道中的 Agent 任务交互](features/agent-integration/README.md)
- [OpenAgentRuntime 产品能力](features/agent-runtime/README.md)
- [Agent 开发执行环境功能](features/agent-development/README.md)
- [AI Chat Workspace 功能组合包](kits/ai-chat-workspace/README.md)
- [贡献与维护规范](CONTRIBUTING.md)
- [Agent 工作规范](AGENTS.md)

## 首批覆盖产品

ChatGPT、Claude、Gemini、Microsoft Copilot、Perplexity、Grok、Kimi、Cursor、OpenAgentRuntime，以及开发者工具方向的 LoopForge、DevPod、Coder、GitHub Codespaces、Docker 和 Nx。Cursor 属于 AI 编程产品，其 Agent 对话界面作为相邻领域参考；OpenAgentRuntime 属于 Coding Agent Runtime 开发者接口；LoopForge、DevPod、Coder、Codespaces、Docker 和 Nx 用于观察 Agent 开发执行环境相关的产品能力。不同类别不混为一类。

## 文档状态

- `captured`：已收集，尚未充分核实。
- `verified`：来源可靠或已通过可重复方式核验。
- `spec-ready`：功能规格、边界和验收标准已具备评审条件。
- `deprecated`：不再推荐或已过时；保留历史记录。

成熟度 `maturity` 与文档状态 `status` 分开：成熟度描述证据和设计理解程度，状态描述文档维护状态。产品功能提案使用 `maturity: proposal`，不能当作已有产品能力的观察证据。

## 原则

1. **事实与建议分开**：观察记录只写来源支持的事实；推导出的建议写入功能规格并标注为设计要求。
2. **来源可追溯**：记录官方 URL、发布日期或版本（可获得时）、观察日期和核验状态。
3. **不复制受版权保护的内容**：以自己的语言总结；截图优先链接到官方来源，不搬运整篇文章或图片。
4. **不把单一实现当作标准**：多个产品的相似实现可以提高可信度，但仍需说明适用场景和取舍。
5. **功能规格保持技术无关**：描述用户价值、可见行为、状态、边界和验收条件，不写具体架构、接口、数据库结构或技术实现方案。
6. **避免虚构**：无法确认的信息标为 `unknown` 或 `needs-verification`，不得补猜。
7. **可直接转化**：每项 `spec-ready` 功能应包含可执行的验收标准。

## 本地预览

需要 Python 3.11 或更高版本。

```bash
python -m pip install -r requirements-docs.txt
python scripts/prepare_docs.py
zensical serve
```

构建静态网站：

```bash
python scripts/prepare_docs.py
zensical build --clean --strict
```

原始 Markdown 保持在现有目录；`.build/` 是本地/CI 临时构建目录，不提交到仓库。

## 自动发布

每次向 `main` 推送或合并 PR 后，GitHub Actions 会先执行目录 ID 校验，再构建静态网站。主分支构建成功后自动部署到 GitHub Pages；PR 只执行校验和构建，不发布网站。
