# 更新日志

所有项目的显著变更都将记录在此文件中。

## [1.0.0] - 2026-03-12

### Added

#### 核心功能
- ✅ ArXiv 论文自动抓取
- ✅ AI 智能初筛和评分
- ✅ 论文深度解析
- ✅ 术语概念提取
- ✅ Obsidian 知识库同步
- ✅ Zotero 文献管理集成

#### 脚本
- `scripts/daily/fetch_papers.py` - ArXiv 论文获取
- `scripts/daily/screen_papers.py` - 智能筛选评分
- `scripts/daily/full_pipeline.py` - 完整流水线
- `scripts/analyze/deep_dive.py` - 深度解析
- `scripts/obsidian/sync.py` - Obsidian 同步
- `scripts/zotero/import.py` - Zotero 导入

#### 配置
- 完整的 YAML 配置系统
- 支持类别、关键词、作者过滤
- 可自定义评分权重
- 代理设置支持

#### 文档
- 详细的 README 文档
- 配置模板和说明
- 论文笔记模板
- 概念笔记模板

### Features

- 📅 **每日自动流水线**: 定时获取、筛选、分析
- 🔍 **智能评分**: 创新、影响、可读、相关四维度
- 📝 **多级分析**: 快速摘要 → 深度解析 → 批判分析
- 🏷️ **知识图谱**: 自动提取术语，构建概念网络
- 📚 **Obsidian 集成**: 自动创建笔记，维护索引
- 🔗 **Zotero 集成**: 无缝导入，自动标签

### Technical

- Python 3.10+ 支持
- 异步 API 调用
- 本地缓存机制
- 错误重试机制

---

## [0.1.0] - 2026-03-01

### Initial

- 项目构思
- 架构设计
- 技术选型

---

[Unreleased]: https://github.com/yourusername/arxiv-paper-processor/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/arxiv-paper-processor/releases/tag/v1.0.0
[0.1.0]: https://github.com/yourusername/arxiv-paper-processor/releases/tag/v0.1.0
