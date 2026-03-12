---
name: arxiv-paper-processor
description: "AI-powered ArXiv paper automation system. Daily fetching, intelligent screening, deep analysis, concept extraction, and seamless integration with Obsidian and Zotero. Use when users need to: (1) Get daily ArXiv paper recommendations, (2) Analyze and summarize research papers, (3) Extract and manage technical concepts, (4) Sync papers to Obsidian vault, (5) Import papers to Zotero, (6) Build personal knowledge graph from papers. Supports full pipeline automation or manual processing of individual papers."
metadata:
  clawdbot:
    emoji: "📚"
    requires:
      bins: ["python3", "pip"]
      python_packages: ["requests", "feedparser", "pyyaml", "markdown"]
      workspace: true
---

# ArXiv Paper Processor

AI-powered research paper automation with Obsidian and Zotero integration.

## When to Use This Skill

This skill is triggered for paper-related requests:

- "今天有什么新论文？"
- "帮我分析这篇论文"
- "提取论文里的术语"
- "同步到 Obsidian"
- "导入到 Zotero"
- "生成每日推荐"

## Quick Commands

### Daily Pipeline

```bash
# Run full daily pipeline
python3 scripts/daily/full_pipeline.py

# Fetch today's papers
python3 scripts/daily/fetch_papers.py

# Screen and score papers
python3 scripts/daily/screen_papers.py
```

### Paper Analysis

```bash
# Quick summary (1-minute read)
python3 scripts/analyze/summarize.py --paper <arxiv_id>

# Deep analysis
python3 scripts/analyze/deep_dive.py --paper <arxiv_id>

# Critical review
python3 scripts/analyze/critical_review.py --paper <arxiv_id>

# Extract concepts
python3 scripts/analyze/extract_concepts.py --paper <arxiv_id>
```

### Obsidian Integration

```bash
# Sync all papers to Obsidian
python3 scripts/obsidian/sync.py

# Update paper index
python3 scripts/obsidian/update_index.py

# Update concept graph
python3 scripts/obsidian/update_graph.py
```

### Zotero Integration

```bash
# Import paper to Zotero
python3 scripts/zotero/import.py --paper <arxiv_id>

# Sync tags and notes
python3 scripts/zotero/sync.py
```

## Configuration

Required configuration in `config/config.yaml`:

```yaml
arxiv:
  categories:
    - cs.AI
    - cs.CV

daily:
  schedule: "0 9 * * *"
  max_papers: 50

obsidian:
  vault_path: "/path/to/vault"

zotero:
  library_id: "your-id"
  api_key: "your-key"
```

## Output Structure

```
obsidian-vault/
├── 00 - Inbox/
│   └── 2026-03-12-daily-papers.md
├── 01 - Papers/
│   └── paper-title.md
├── 02 - Concepts/
│   └── concept-name.md
└── 99 - Meta/
    ├── paper-index.md
    └── concept-graph.md
```

## Best Practices

1. **Run daily pipeline at morning** - Get fresh papers
2. **Review scores before deep analysis** - Save API costs
3. **Sync to Obsidian regularly** - Keep vault updated
4. **Extract concepts consistently** - Build knowledge graph

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| ArXiv fetch failed | Network/Rate limit | Retry after 5 min |
| Zotero auth error | Invalid API key | Check config.yaml |
| Obsidian sync failed | Wrong vault path | Verify vault_path |
| AI analysis failed | API rate limit | Wait and retry |

## Security Notes

- API keys stored in config.yaml (gitignored)
- All data processed locally
- No paper content uploaded externally
- Support proxy configuration

## Examples

### Get Daily Recommendations

```bash
python3 scripts/daily/fetch_papers.py
python3 scripts/daily/screen_papers.py --min-score 7.5
```

### Analyze Single Paper

```bash
# Full analysis pipeline
python3 scripts/analyze/full_analysis.py \
  --paper 2601.10611 \
  --output-dir data/papers/molmo2
```

### Sync to Obsidian

```bash
# Sync today's papers
python3 scripts/obsidian/sync.py --date today

# Sync all unprocessed papers
python3 scripts/obsidian/sync.py --all
```

## See Also

- [Configuration Guide](references/config-guide.md)
- [ArXiv API Reference](references/arxiv-api.md)
- [Zotero API Reference](references/zotero-api.md)
- [Obsidian Format](references/obsidian-format.md)
