# 项目摘要

**项目名称**: ArXiv Paper Processor  
**版本**: 1.0.0  
**创建时间**: 2026-03-12  
**许可证**: Apache 2.0

## 📋 项目概述

AI 驱动的论文自动解析与分析系统，支持每日自动抓取、智能筛选、深度解析、术语提取、Obsidian/Zotero 集成。

## 📊 项目统计

| 项目 | 数量 |
|------|------|
| 文件数 | 14 |
| Python 脚本 | 6 |
| 模板文件 | 2 |
| 配置文件 | 1 |
| 总大小 | 176KB |

## 📁 项目结构

```
arxiv-paper-processor/
├── README.md                    # 主文档 (详细说明)
├── SKILL.md                     # OpenClaw Skill 定义
├── LICENSE                      # Apache 2.0
├── CHANGELOG.md                 # 更新日志
├── requirements.txt             # Python 依赖
├── .gitignore                   # Git 忽略规则
│
├── config/
│   └── config.example.yaml     # 配置模板
│
├── scripts/
│   ├── daily/                  # 每日流水线
│   │   ├── fetch_papers.py     # 抓取论文
│   │   ├── screen_papers.py    # 智能筛选
│   │   └── full_pipeline.py    # 完整流程
│   │
│   ├── analyze/                # 分析脚本
│   │   └── deep_dive.py        # 深度解析
│   │
│   ├── obsidian/               # Obsidian 集成
│   │   └── sync.py             # 同步脚本
│   │
│   └── zotero/                 # Zotero 集成
│       └── import.py           # 导入脚本
│
└── assets/templates/           # 模板
    ├── paper-template.md       # 论文模板
    └── concept-template.md     # 概念模板
```

## 🎯 核心功能

### 1. 每日论文流水线

```
抓取 → 初筛 → 解析 → 提取 → 同步
  ↓      ↓      ↓      ↓      ↓
ArXiv  AI评分  深读  术语   Obsidian
                              ↓
                           Zotero
```

### 2. 智能评分系统

| 维度 | 权重 | 说明 |
|------|------|------|
| 创新性 | 30% | 方法新颖程度 |
| 影响力 | 30% | 潜在影响范围 |
| 可读性 | 20% | 内容清晰程度 |
| 相关性 | 20% | 用户研究相关度 |

### 3. 知识管理

- **论文笔记**: 自动生成结构化笔记
- **概念图谱**: 自动构建术语网络
- **索引维护**: 自动更新目录页

## 🚀 快速使用

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置
cp config/config.example.yaml config/config.yaml
# 编辑 config.yaml，设置 Obsidian 路径和 Zotero API

# 3. 运行流水线
python3 scripts/daily/full_pipeline.py

# 4. 查看结果
# Obsidian 笔记库已更新
```

## ⚙️ 主要命令

| 命令 | 功能 |
|------|------|
| `python3 scripts/daily/fetch_papers.py` | 获取最新论文 |
| `python3 scripts/daily/screen_papers.py` | 智能筛选 |
| `python3 scripts/analyze/deep_dive.py --paper ID` | 深度解析 |
| `python3 scripts/obsidian/sync.py` | 同步到 Obsidian |
| `python3 scripts/zotero/import.py --paper ID` | 导入到 Zotero |

## 📝 输出示例

### 每日推荐

```
📅 今日 ArXiv 推荐 (2026-03-12)
━━━━━━━━━━━━━━━━━━━━━━━━━━
🔥 高分推荐 (Score ≥ 8.0)

1. Molmo2: Vision-Language with Grounding [9.2/10]
   关键词: 视频理解、定位、开源
   速读: 本文提出 Molmo2...

2. Efficient LLM Inference [8.8/10]
   ...
```

### 论文笔记

```markdown
# 📖 Molmo2: Open Weights for VLMs

**ArXiv ID**: 2601.10611
**评分**: 9.2/10

## 📝 一句话总结
Molmo2 是开源视觉-语言模型，在视频指向和跟踪上超越专有模型。

## 🏗️ 技术架构
- 方法: Transformer, 视觉-语言模型
- 组件: 编码器, 解码器, 定位头
...
```

## 🔧 配置要点

### Obsidian

```yaml
obsidian:
  enabled: true
  vault_path: "/path/to/your/vault"
```

### Zotero

```yaml
zotero:
  enabled: true
  library_id: "your-id"
  api_key: "your-key"  # 从 https://www.zotero.org/settings/keys
```

## 🛡️ 安全

- ✅ 本地数据处理
- ✅ 敏感配置 gitignore
- ✅ API 密钥环境变量
- ✅ 不上传论文内容

## 📞 支持

- GitHub Issues
- Discord 社区
- 文档: 见 README.md

---

**项目完成时间**: 2026-03-12  
**作者**: OpenClaw Community
