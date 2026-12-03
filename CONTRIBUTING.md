# 贡献指南

## 新增观察
使用 `templates/observation.md`。每条观察应关联产品、观察日期、来源 URL、证据摘要、核验状态和局限。来源优先官方产品页面、帮助中心、发布说明和官方演示。

## 新增产品
使用 `templates/product.md`。只记录稳定的产品定位、官方入口、平台和公开文档，不堆砌未经验证的功能清单。

## 新增功能规格
使用 `templates/feature.md`。功能应是用户可感知的独立能力，不按页面或按钮简单拆分。验收标准应可观察、可测试。

## 新增模式与组合包
使用 `templates/pattern.md` 和 `templates/kit.md`。模式总结跨产品可复用的交互规律；组合包按场景组合功能，并说明依赖与裁剪建议。

## ID 规则
- 功能：`F-NNN`
- 模式：`PAT-NNN`
- 其他实体使用各自目录内唯一 ID。
新增前先检查全库 ID 唯一性。

## 提交前检查
运行 `python scripts/validate_catalog.py`。Markdown 文件应使用 UTF-8，链接使用相对路径或完整 URL。