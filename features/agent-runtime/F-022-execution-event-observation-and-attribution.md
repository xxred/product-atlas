---
id: F-022
title: Agent 执行事件观察与归属呈现
status: captured
maturity: initial
category: agent-runtime
---

# F-022 Agent 执行事件观察与归属呈现

## 用户价值

集成应用能够及时了解 Agent 执行期间发生的用户输入、文本输出、工具活动、阶段变化和结束结果，并识别事件来自主 Agent 还是某个协作 Agent，以便形成可信的活动时间线和结果反馈。

## 问题

只显示最后一段文本会让用户无法判断任务是否仍在执行、工具是否已调用、哪个 Agent 产生了结果。不同 Runtime 的原生事件格式不同，宿主如果无法保持事件顺序和来源归属，就容易丢失活动事实或把子 Agent 的进展误认为主任务完成。

## 角色与前置条件

- **角色**：集成 OAR 的应用开发者、工作台用户、排查执行问题的开发者。
- **前置条件**：已创建或恢复会话；目标 Runtime 能提供相应事件和归属信息。
- 宿主决定哪些事件面向终端用户展示、哪些仅用于诊断，以及是否保存历史。

## 主流程

1. 会话打开后，宿主订阅该会话的执行事件。
2. 新事件到达时，宿主按事件顺序更新活动展示。
3. 对文本输出、工具开始/进展/结束、阶段变化和本轮结束等事实，展示适合用户理解的状态和摘要。
4. 对包含 Agent 归属信息的事件，标明来自主 Agent 还是对应的协作 Agent。
5. 用户可查看当前活动；在宿主保留记录的情况下，可回看该次执行的历史记录。
6. 需要排查问题时，开发者可使用完整记录核对实际发生的事件；记录不完整时应明确告知。

## 状态变化

| 状态 | 含义 |
|---|---|
| not-subscribed | 尚未开始观察会话事件 |
| streaming | 正在接收当前会话事件 |
| replaying | 正在读取已有记录并继续接收新事件 |
| complete | 已观察到本轮结束或记录的正常结束标记 |
| incomplete | 记录缺少结束标记或观察过程被中断，不能视为完整执行记录 |
| unavailable | 当前 Runtime 不提供某项事件或归属信息 |

状态流转：not-subscribed → streaming / replaying；streaming / replaying → complete（收到明确结束事实）或 incomplete（流被中断、记录不完整）；当 Runtime 不提供特定类型事件或 Agent 归属时，对相应信息标记 unavailable，而不是伪造来源。

## 边界与异常

- 事件只能反映 Runtime 实际报告或 OAR 明确记录的事实；未观察到的内容不能补写成已发生。
- 事件顺序和归属信息对用户可见的价值在于时间线、活动来源和执行结果，不意味着展示模型隐藏思维过程。
- 不同 Runtime 的 Agent 归属精度不同；缺少归属证据时应显示未知，不得根据名称猜测。
- OAR 的可恢复事件流不等于宿主已经拥有跨重启的长期历史浏览；历史保存及索引由宿主决定。
- CLI 记录如果缺少正常结束标记，应显示为不完整记录。
- 使用量或模型请求等扩展观察能力可能需要显式启用，并且只在部分 Runtime 上提供；不应默认视为每个会话都有。

## 验收标准

- 用户能看到当前会话的最新活动和本轮结束结果。
- 事件展示保持实际发生顺序，不把控制请求回执误作执行事实。
- 能识别的主 Agent 和子 Agent 活动有明确来源标签。
- 归属信息不可用时明确显示未知或不支持。
- 不完整记录不会被显示为完整成功执行。
- 宿主未持久化的历史不会被误认为可以跨会话或重启检索。
- 产品不展示隐藏思维过程作为“执行透明度”。

## 证据与说明

- 产品观察：[OBS-20261207-OAR-03](../../observations/2026/2026-12-07-oar-session-records.md)。
- 官方来源：[Record stream](https://github.com/botiverse/oar/blob/main/docs/spec/record-stream.md)、[Session graph and cursor](https://github.com/botiverse/oar/blob/main/docs/spec/session-graph-and-cursor.md)、[Runtime matrix](https://github.com/botiverse/oar/blob/main/docs/spec/runtime-matrix.md)。
- 与通用 [F-013](../agent-integration/F-013-run-execution-history.md)、[F-014](../agent-integration/F-014-agent-identity-and-status.md) 和 [F-016](../agent-integration/F-016-agent-progress-and-result-reporting.md) 关联。
