<p align="center">
  <img src="docs/images/logo.png" alt="ArXiv Paper Processor" width="180">
</p>

<h1 align="center">ArXiv Paper Processor</h1>

<p align="center">
  <strong>🤖 AI 驱动的论文自动解析与分析系统</strong>
</p>

<p align="center">
  每日自动抓取 · 智能初筛 · 深度解析 · 术语提取 · Obsidian 集成 · Zotero 同步
</p>

<p align="center">
  <a href="#-功能特性">功能</a> •
  <a href="#-快速开始">快速开始</a> •
  <a href="#-使用指南">使用指南</a> •
  <a href="#-工作流">工作流</a> •
  <a href="#-配置">配置</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/OpenClaw-2026.3+-blue.svg" alt="OpenClaw">
  <img src="https://img.shields.io/badge/Python-3.10+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/License-Apache%202.0-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/Zotero-Compatible-purple.svg" alt="Zotero">
</p>

---

## 📖 项目介绍

**ArXiv Paper Processor** 是一个面向研究者的 OpenClaw Skill，提供全自动的论文处理流水线：

- 📅 **每日自动抓取** - 定时获取 ArXiv 最新论文
- 🔍 **智能初筛** - AI 自动评分，生成每日推荐列表
- 📚 **深度解析** - 完整解读、快速摘要、批判性分析
- 🏷️ **术语提取** - 自动识别专业术语，沉淀知识图谱
- 📝 **Obsidian 集成** - 一键写入，自动维护知识库结构
- 🔗 **Zotero 同步** - 无缝连接文献管理工具

### 效果演示

```
📅 每日推荐 (2026-03-12)
━━━━━━━━━━━━━━━━━━━━━━━━━━
🔥 高分推荐 (Score > 8.5)

1. Molmo2: Open Weights for VLMs
   Score: 9.2 | AI/ML | ICLR 2026
   → 视频理解、定位能力突出

2. Efficient Attention Mechanisms
   Score: 8.7 | NLP | arXiv
   → 线性注意力优化

💡 相关推荐 (基于你的兴趣)

3. Vision Transformers Survey
   Score: 8.4 | CV | CVPR 2026
   → 与你的历史阅读相关

━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 今日统计: 新增 47 篇 | 已筛选 12 篇 | 已解析 3 篇
```

---

## ✨ 功能特性

### 1. 每日论文流水线

| 阶段 | 功能 | 输出 |
|------|------|------|
| 🌅 **抓取** | 定时获取 ArXiv 最新论文 | 原始论文列表 |
| 🔬 **初筛** | AI 评分（创新性、影响力、可读性） | 推荐列表 |
| 📝 **摘要** | 生成快速摘要（1分钟阅读） | 摘要卡片 |
| 📖 **解析** | 深度解读（方法、实验、局限） | 完整分析 |
| 🎯 **批判** | 批判性分析（优点、缺点、改进） | 批判报告 |

### 2. 术语知识图谱

```
📚 术语提取示例

论文: "Attention Is All You Need"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

核心术语:
├── Transformer          → [已存在] 更新关联
├── Self-Attention       → [新术语] 创建概念页
├── Multi-Head Attention → [新术语] 创建概念页
└── Positional Encoding  → [已存在] 添加引用

自动创建:
├── concepts/transformer.md
├── concepts/self-attention.md
└── concepts/multi-head-attention.md

知识图谱更新:
├── transformer → related: [bert, gpt, t5]
└── attention → related: [cnn, rnn, lstm]
```

### 3. Obsidian 集成

**自动创建的笔记结构：**

```
vault/
├── 📁 00 - Inbox/                    # 每日推荐
│   └── 2026-03-12-daily-papers.md
│
├── 📁 01 - Papers/                   # 论文解析
│   ├── attention-is-all-you-need.md
│   └── molmo2-technical-report.md
│
├── 📁 02 - Concepts/                 # 术语概念
│   ├── transformer.md
│   ├── attention-mechanism.md
│   └── vision-language-model.md
│
├── 📁 03 - Reviews/                  # 批判分析
│   └── molmo2-critical-analysis.md
│
├── 📁 99 - Meta/                     # 元数据
│   ├── paper-index.md               # 论文索引
│   ├── concept-graph.md             # 概念图谱
│   └── reading-stats.md             # 阅读统计
│
└── 📄 README.md                      # 导航主页
```

### 4. Zotero 集成

- ✅ 自动导入到 Zotero 库
- ✅ 同步标签和笔记
- ✅ 关联 PDF 文件
- ✅ 生成引用密钥

---

## 🚀 快速开始

### 前置要求

```bash
# 必需
- OpenClaw >= 2026.3.0
- Python >= 3.10
- Obsidian (可选但推荐)
- Zotero (可选)

# Python 依赖
pip install -r requirements.txt
```

### 安装

#### 方式一：从 ClawHub 安装

```bash
openclaw skill install arxiv-paper-processor
```

#### 方式二：从源码安装

```bash
git clone https://github.com/yourusername/arxiv-paper-processor.git
cd arxiv-paper-processor
openclaw skill install .
```

### 配置

```bash
# 复制配置模板
cp config/config.example.yaml config/config.yaml

# 编辑配置
vim config/config.yaml
```

**最小配置：**

```yaml
arxiv:
  categories:
    - cs.AI
    - cs.CV
    - cs.LG
  
daily:
  schedule: "0 9 * * *"  # 每天9点
  max_papers: 50
  min_score: 7.0

obsidian:
  vault_path: "/path/to/your/vault"
  
zotero:
  enabled: true
  library_id: "your-library-id"
  api_key: "your-api-key"
```

### 首次运行

```bash
# 手动运行一次，测试配置
python3 scripts/daily/fetch_papers.py

# 查看今日推荐
openclaw agent --message "查看今日论文推荐"
```

---

## 📖 使用指南

### 1. 每日推荐

```
用户: 今天有什么新论文？
OpenClaw: 📅 今日 ArXiv 推荐 (2026-03-12)

🔥 高分推荐 (Top 3)

1. Molmo2: Vision-Language with Grounding [9.2/10]
   关键词: 视频理解、定位、开源
   速读: 本文提出 Molmo2，在视频指向和跟踪任务上超越专有模型...
   链接: [查看详情] [加入Zotero]

2. Efficient LLM Inference [8.8/10]
   关键词: 推理优化、KV缓存
   ...

3. Multi-Modal Reasoning [8.5/10]
   ...

━━━━━━━━━━━━━━━━━━━━
💡 操作: [全部导入Zotero] [批量摘要] [深度解析]
```

### 2. 单篇论文解析

```
用户: 详细解析这篇 Molmo2 论文
OpenClaw: 📖 正在深度解析: Molmo2...

[1/5] 提取元信息... ✓
[2/5] 分析技术架构... ✓
[3/5] 解读实验结果... ✓
[4/5] 提取关键术语... ✓
[5/5] 生成批判分析... ✓

📁 已生成:
   • 完整解析: papers/molmo2-deep-dive.md
   • 快速摘要: papers/molmo2-summary.md
   • 批判分析: reviews/molmo2-critical.md
   • 术语笔记: concepts/molmo2-key-concepts.md
   
🔗 已同步到 Zotero

💡 下一步: [查看解析] [继续分析相关论文]
```

### 3. 术语知识管理

```
用户: 把我最近看过的论文里的术语整理一下
OpenClaw: 🏷️ 正在整理术语知识图谱...

发现 23 个新术语:
├── 高频术语 (出现>3次)
│   ├── Vision Transformer
│   ├── Cross-Modal Attention
│   └── Contrastive Learning
│
├── 新兴概念 (近30天)
│   ├── Mamba Architecture
│   └── Mixture of Experts
│
└── 术语关联建议
    ├── Transformer ↔ Attention
    ├── VLM ↔ Multi-Modal
    └── LLM ↔ Fine-tuning

📁 已更新:
   • concepts/ 目录 (新增 15 个概念页)
   • concept-graph.md (关系图谱)
   
💡 查看: [概念图谱] [术语索引]
```

### 4. Obsidian 工作流

```
用户: 把今天的论文整理到 Obsidian
OpenClaw: 📝 正在同步到 Obsidian...

同步进度:
├── 00 - Inbox/2026-03-12-daily-papers.md ... ✓
├── 01 - Papers/ (3篇新论文) ... ✓
├── 02 - Concepts/ (12个术语) ... ✓
├── 99 - Meta/paper-index.md ... ✓
└── README.md (导航页更新) ... ✓

📊 同步完成:
   • 新增论文: 3 篇
   • 新增术语: 12 个
   • 更新概念: 8 个
   
🎯 Obsidian 已就绪，开始阅读吧！
```

---

## ⚙️ 配置详解

### 完整配置示例

```yaml
# config/config.yaml

# ArXiv 配置
arxiv:
  # 订阅类别
  categories:
    - cs.AI           # 人工智能
    - cs.CV           # 计算机视觉
    - cs.LG           # 机器学习
    - cs.CL           # 计算语言学
    - cs.RO           # 机器人
  
  # 搜索关键词
  keywords:
    include:
      - "vision language model"
      - "multimodal"
      - "transformer"
    exclude:
      - "survey"
      - "review"
  
  # 作者过滤
  authors:
    include: []       # 指定作者
    exclude: []       # 排除作者

# 每日流水线配置
daily:
  # 定时任务 (cron 表达式)
  schedule: "0 9 * * *"
  
  # 抓取数量
  max_papers: 50
  
  # 初筛阈值 (0-10)
  min_score: 7.0
  
  # 评分权重
  scoring:
    innovation: 0.3   # 创新性
    impact: 0.3       # 影响力
    readability: 0.2  # 可读性
    relevance: 0.2    # 相关性
  
  # 通知设置
  notification:
    enabled: true
    min_score: 8.0    # 只通知高分论文

# AI 解析配置
analysis:
  # 解析深度
  depth: "detailed"   # quick, detailed, comprehensive
  
  # 生成内容
  generate:
    summary: true     # 快速摘要
    deep_dive: true   # 深度解析
    critical: true    # 批判分析
    concepts: true    # 术语提取
  
  # 语言设置
  language: "zh-CN"   # 输出语言

# Obsidian 配置
obsidian:
  enabled: true
  vault_path: "/Users/username/Documents/Obsidian Vault"
  
  # 目录结构
  structure:
    inbox: "00 - Inbox"
    papers: "01 - Papers"
    concepts: "02 - Concepts"
    reviews: "03 - Reviews"
    meta: "99 - Meta"
  
  # 模板设置
  templates:
    paper: "assets/templates/paper-template.md"
    concept: "assets/templates/concept-template.md"
    daily: "assets/templates/daily-template.md"
  
  # 自动维护
  auto_maintenance:
    update_index: true      # 更新索引页
    update_graph: true      # 更新概念图谱
    daily_cleanup: true     # 每日清理

# Zotero 配置
zotero:
  enabled: true
  library_type: "user"      # user 或 group
  library_id: "12345678"
  api_key: "your-api-key"
  
  # 同步设置
  sync:
    auto_import: true       # 自动导入
    auto_tag: true          # 自动标签
    link_pdf: true          # 关联 PDF
  
  # 收藏夹设置
  collections:
    default: "ArXiv Daily"
    by_category: true       # 按类别分类

# 存储配置
storage:
  # 本地缓存
  cache_dir: "data/cache"
  cache_duration: 7         # 天
  
  # 论文存储
  papers_dir: "data/papers"
  
  # 日志
  log_dir: "logs"
  log_level: "INFO"

# 高级设置
advanced:
  # 并发数
  concurrency: 3
  
  # 重试次数
  max_retries: 3
  
  # 超时设置
  timeout: 30
  
  # 代理设置
  proxy:
    enabled: false
    http: "http://127.0.0.1:7890"
    https: "http://127.0.0.1:7890"
```

---

## 🔄 工作流

### 完整流水线

```
┌─────────────────────────────────────────────────────────────┐
│                   每日论文处理流水线                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🌅 Stage 1: 抓取 (Daily Fetch)                            │
│  ├── 定时触发 (每天 9:00)                                  │
│  ├── 查询 ArXiv API                                        │
│  ├── 获取最近 24h 论文                                     │
│  └── 去重、去已处理                                        │
│                          ↓                                  │
│  🔍 Stage 2: 初筛 (Screening)                              │
│  ├── AI 评分 (创新性、影响力、可读性、相关性)              │
│  ├── 过滤低分 (< 7.0)                                      │
│  ├── 按分数排序                                            │
│  └── 生成推荐列表                                          │
│                          ↓                                  │
│  📝 Stage 3: 摘要 (Summarization)                          │
│  ├── 生成快速摘要 (1min 阅读)                              │
│  ├── 提取关键词                                            │
│  └── 生成标签                                              │
│                          ↓                                  │
│  📖 Stage 4: 深度解析 (Deep Analysis)                      │
│  ├── 解析技术架构                                          │
│  ├── 解读实验结果                                          │
│  ├── 分析优缺点                                            │
│  └── 生成完整报告                                          │
│                          ↓                                  │
│  🏷️ Stage 5: 术语提取 (Concept Extraction)                │
│  ├── 识别专业术语                                          │
│  ├── 创建概念笔记                                          │
│  └── 更新知识图谱                                          │
│                          ↓                                  │
│  📝 Stage 6: Obsidian 同步                                 │
│  ├── 写入论文笔记                                          │
│  ├── 写入术语笔记                                          │
│  ├── 更新索引页                                            │
│  └── 更新概念图谱                                          │
│                          ↓                                  │
│  🔗 Stage 7: Zotero 同步                                   │
│  ├── 导入到 Zotero                                         │
│  ├── 添加标签                                              │
│  └── 关联 PDF                                              │
│                          ↓                                  │
│  📊 Stage 8: 通知 (Notification)                           │
│  ├── 推送高分论文提醒                                      │
│  └── 发送阅读建议                                          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 手动触发流程

```bash
# 完整流程
python3 scripts/daily/full_pipeline.py

# 单独步骤
python3 scripts/daily/fetch_papers.py
python3 scripts/daily/screen_papers.py
python3 scripts/analyze/summarize.py --paper <id>
python3 scripts/analyze/deep_dive.py --paper <id>
python3 scripts/analyze/extract_concepts.py --paper <id>
python3 scripts/obsidian/sync.py
python3 scripts/zotero/import.py
```

---

## 📁 项目结构

```
arxiv-paper-processor/
├── 📄 README.md                    # 本文档
├── 📄 LICENSE                      # Apache 2.0
├── 📄 SKILL.md                     # OpenClaw Skill 定义
├── 📄 requirements.txt             # Python 依赖
│
├── 📁 config/                      # 配置
│   ├── config.example.yaml        # 配置模板
│   └── config.yaml                # 实际配置 (gitignore)
│
├── 📁 scripts/                     # 核心脚本
│   ├── 📁 daily/                  # 每日流水线
│   │   ├── fetch_papers.py        # 抓取论文
│   │   ├── screen_papers.py       # 智能初筛
│   │   ├── generate_daily.py      # 生成日报
│   │   └── full_pipeline.py       # 完整流程
│   │
│   ├── 📁 analyze/                # 分析脚本
│   │   ├── summarize.py           # 快速摘要
│   │   ├── deep_dive.py           # 深度解析
│   │   ├── critical_review.py     # 批判分析
│   │   └── extract_concepts.py    # 术语提取
│   │
│   ├── 📁 obsidian/               # Obsidian 集成
│   │   ├── sync.py                # 同步到 Obsidian
│   │   ├── update_index.py        # 更新索引
│   │   ├── update_graph.py        # 更新概念图
│   │   └── templates.py           # 模板处理
│   │
│   └── 📁 zotero/                 # Zotero 集成
│       ├── import.py              # 导入到 Zotero
│       ├── sync.py                # 同步标签
│       └── utils.py               # 工具函数
│
├── 📁 references/                  # 参考资料
│   ├── arxiv-api.md               # ArXiv API 文档
│   ├── zotero-api.md              # Zotero API 文档
│   └── obsidian-format.md         # Obsidian 格式规范
│
├── 📁 assets/                      # 资源文件
│   └── 📁 templates/              # 模板
│       ├── paper-template.md
│       ├── concept-template.md
│       └── daily-template.md
│
├── 📁 data/                        # 数据 (gitignore)
│   ├── 📁 cache/                  # 缓存
│   ├── 📁 papers/                 # 论文数据
│   └── 📁 concepts/               # 概念数据
│
└── 📁 logs/                        # 日志 (gitignore)
    └── daily.log
```

---

## 🔧 高级用法

### 自定义评分模型

```python
# scripts/daily/screen_papers.py

def custom_score(paper):
    """自定义评分函数"""
    score = 0
    
    # 作者权重
    if paper['authors'] in my_favorite_authors:
        score += 2.0
    
    # 关键词匹配
    for keyword in my_research_interests:
        if keyword in paper['abstract']:
            score += 1.0
    
    # 引用数
    if paper.get('citations', 0) > 100:
        score += 1.5
    
    return score
```

### 自定义模板

```markdown
<!-- assets/templates/my-paper-template.md -->

# {{title}}

**作者**: {{authors}}
**日期**: {{date}}
**分数**: {{score}}/10
**标签**: {{tags}}

## 一句话总结

{{one_sentence_summary}}

## 为什么重要

{{importance}}

## 关键方法

{{key_methods}}

## 与我相关

{{relevance_to_me}}

## Zotero

{{zotero_link}}
```

### API 集成

```python
# 使用 API 获取论文
from scripts.daily.fetch_papers import ArxivFetcher

fetcher = ArxivFetcher()
papers = fetcher.fetch(
    categories=['cs.AI', 'cs.CV'],
    date_from='2026-03-01',
    max_results=50
)

# 分析单篇
from scripts.analyze.deep_dive import PaperAnalyzer

analyzer = PaperAnalyzer()
analysis = analyzer.analyze(
    paper=papers[0],
    depth='comprehensive',
    language='zh-CN'
)
```

---

## 🛡️ 安全与隐私

### 数据安全

- ✅ 所有数据存储在本地
- ✅ 不上传论文内容到外部
- ✅ API 密钥使用环境变量
- ✅ 支持代理配置

### 隐私保护

- ✅ 不收集用户阅读历史
- ✅ 不上传个人笔记
- ✅ 本地 AI 处理（可选）

### 最佳实践

```bash
# 使用环境变量存储敏感信息
export ZOTERO_API_KEY="your-key"
export OPENAI_API_KEY="your-key"

# 定期清理缓存
python3 scripts/maintenance/cleanup.py --days 30

# 备份数据
cp -r data/papers backup/$(date +%Y%m%d)
```

---

## 🤝 贡献

欢迎贡献！请参考 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 开发流程

```bash
# 1. Fork 项目
# 2. 创建分支
git checkout -b feature/amazing-feature

# 3. 开发
# 编辑代码...

# 4. 测试
python3 -m pytest tests/

# 5. 提交
git commit -m "Add amazing feature"

# 6. 推送
git push origin feature/amazing-feature

# 7. 创建 PR
```

---

## 📞 支持与反馈

- **GitHub Issues**: [报告问题](https://github.com/yourusername/arxiv-paper-processor/issues)
- **Discord**: [加入社区](https://discord.gg/openclaw)
- **Email**: support@example.com

---

## 📄 许可

本项目采用 [Apache 2.0](LICENSE) 许可。

---

<p align="center">
  Made with ❤️ for Researchers
</p>
