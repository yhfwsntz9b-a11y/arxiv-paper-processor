#!/usr/bin/env python3
"""
Obsidian 同步
功能: 将论文和概念同步到 Obsidian
使用: python3 sync.py [--date DATE] [--all]
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List

# 配置
OBSIDIAN_VAULT = os.environ.get('OBSIDIAN_VAULT_PATH', 
                                  str(Path.home() / "Documents" / "Obsidian Vault"))
DATA_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "papers"
MEMORY_DIR = Path.home() / ".openclaw" / "workspace" / "memory"


class ObsidianSyncer:
    """Obsidian 同步器"""
    
    def __init__(self, vault_path: str = None):
        self.vault_path = Path(vault_path) if vault_path else Path(OBSIDIAN_VAULT)
        self.structure = {
            'inbox': '00 - Inbox',
            'papers': '01 - Papers',
            'concepts': '02 - Concepts',
            'reviews': '03 - Reviews',
            'meta': '99 - Meta'
        }
        
        # 创建目录结构
        self._ensure_structure()
    
    def _ensure_structure(self):
        """确保目录结构存在"""
        for key, folder in self.structure.items():
            dir_path = self.vault_path / folder
            if not dir_path.exists():
                print(f"⚠️ 目录不存在: {dir_path}")
                print("请在 config.yaml 中配置正确的 vault_path")
    
    def sync(
        self,
        date: str = None,
        all_papers: bool = False,
        paper_ids: List[str] = None
    ) -> Dict:
        """
        同步论文到 Obsidian
        
        Args:
            date: 日期 (YYYY-MM-DD)
            all_papers: 是否同步所有
            paper_ids: 指定论文ID列表
        
        Returns:
            同步结果统计
        """
        result = {
            'papers_synced': 0,
            'concepts_synced': 0,
            'errors': []
        }
        
        # 确定要同步的论文
        papers_to_sync = []
        
        if paper_ids:
            # 指定论文
            for pid in paper_ids:
                paper_dir = DATA_DIR / pid.replace('.', '_')
                if paper_dir.exists():
                    papers_to_sync.append(paper_dir)
        
        elif all_papers:
            # 所有已解析的论文
            papers_to_sync = list(DATA_DIR.glob("*/"))
        
        elif date:
            # 指定日期
            date_str = date.replace('-', '_')
            paper_dir = DATA_DIR / date_str
            if paper_dir.exists():
                papers_to_sync.append(paper_dir)
        
        else:
            # 今日论文
            today = datetime.now().strftime('%Y-%m-%d')
            paper_dir = DATA_DIR / today.replace('-', '_')
            if paper_dir.exists():
                papers_to_sync.append(paper_dir)
        
        # 同步每篇论文
        for paper_dir in papers_to_sync:
            try:
                self._sync_paper(paper_dir)
                result['papers_synced'] += 1
                
                # 同步概念
                concepts = self._sync_concepts(paper_dir)
                result['concepts_synced'] += concepts
                
            except Exception as e:
                result['errors'].append(f"{paper_dir.name}: {e}")
        
        # 更新索引
        if result['papers_synced'] > 0:
            self._update_index()
        
        # 更新概念图谱
        if result['concepts_synced'] > 0:
            self._update_concept_graph()
        
        return result
    
    def _sync_paper(self, paper_dir: Path):
        """同步单篇论文"""
        print(f"📝 同步论文: {paper_dir.name}")
        
        # 读取分析结果
        analysis_file = paper_dir / 'analysis.json'
        
        if not analysis_file.exists():
            print(f"  ⚠️ 无分析结果，跳过")
            return
        
        with open(analysis_file, 'r', encoding='utf-8') as f:
            analysis = json.load(f)
        
        # 生成笔记
        note_content = self._generate_paper_note(analysis)
        
        # 保存到 Papers 目录
        filename = self._sanitize_filename(analysis['title']) + '.md'
        output_path = self.vault_path / self.structure['papers'] / filename
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(note_content)
        
        print(f"  ✓ 已保存: {filename}")
        
        # 复制 PDF（如果存在）
        # TODO: 实现 PDF 复制
    
    def _sync_concepts(self, paper_dir: Path) -> int:
        """同步论文概念"""
        # 读取分析结果
        analysis_file = paper_dir / 'analysis.json'
        
        if not analysis_file.exists():
            return 0
        
        with open(analysis_file, 'r', encoding='utf-8') as f:
            analysis = json.load(f)
        
        concepts = analysis.get('concepts', {}).get('core_concepts', [])
        
        synced = 0
        for concept in concepts:
            try:
                self._save_concept_note(concept, analysis)
                synced += 1
            except Exception as e:
                print(f"  ⚠️ 概念保存失败: {concept} - {e}")
        
        return synced
    
    def _save_concept_note(self, concept: str, source_paper: Dict):
        """保存概念笔记"""
        filename = self._sanitize_filename(concept) + '.md'
        output_path = self.vault_path / self.structure['concepts'] / filename
        
        # 如果已存在，追加引用
        if output_path.exists():
            with open(output_path, 'r', encoding='utf-8') as f:
                existing = f.read()
            
            # 检查是否已引用
            paper_id = source_paper['paper_id']
            if paper_id not in existing:
                # 追加引用
                with open(output_path, 'a', encoding='utf-8') as f:
                    f.write(f"\n\n### 相关论文\n")
                    f.write(f"- [[{source_paper['title']}]] ({paper_id})\n")
            
            return
        
        # 创建新概念笔记
        content = f"""# {concept}

*概念* | *来源: 研究论文*

## 定义

{concept} 是机器学习/深度学习领域的重要概念。

## 核心要点

- 待补充

## 相关概念

- 待添加

## 相关论文

- [[{source_paper['title']}]] ({source_paper['paper_id']})

---

*最后更新: {datetime.now().strftime('%Y-%m-%d')}*
"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"  ✓ 新概念: {concept}")
    
    def _generate_paper_note(self, analysis: Dict) -> str:
        """生成论文笔记"""
        md = f"""# 📖 {analysis['title']}

**ArXiv ID**: {analysis['paper_id']}
**分析时间**: {analysis['analyzed_at'][:10]}
**评分**: {analysis.get('score', 'N/A')}/10

---

## 📝 一句话总结

{analysis['summary']['one_sentence']}

### 关键要点

"""
        
        for point in analysis['summary']['key_points']:
            md += f"- {point}\n"
        
        md += f"""
## 🏗️ 技术架构

- **方法**: {', '.join(analysis['architecture']['methods'])}
- **组件**: {', '.join(analysis['architecture']['components'])}
- **复杂度**: {analysis['architecture']['complexity']}

## 🧪 实验

- **数据集**: {', '.join(analysis['experiments']['datasets'])}
- **评估指标**: {', '.join(analysis['experiments']['metrics'])}

## 🏷️ 核心概念

"""
        
        for concept in analysis['concepts']['core_concepts']:
            # 创建 Obsidian 链接
            link = self._sanitize_filename(concept)
            md += f"- [[{link}|{concept}]]\n"
        
        md += f"""
## ✨ 总结

**主要贡献**:
"""
        
        for contrib in analysis['conclusion']['main_contributions']:
            md += f"- {contrib}\n"
        
        md += f"""
**潜在应用**:
"""
        
        for app in analysis['conclusion']['potential_applications']:
            md += f"- {app}\n"
        
        md += f"""
---

## 📚 元信息

- **作者**: {', '.join(analysis['metadata']['authors'][:5])}
- **类别**: {', '.join(analysis['metadata']['categories'])}
- **发布时间**: {analysis['metadata']['published'][:10]}
- **PDF**: [下载]({analysis['metadata']['pdf_url']})

---

*笔记生成于 {analysis['analyzed_at'][:19]}*
"""
        
        return md
    
    def _update_index(self):
        """更新论文索引"""
        index_path = self.vault_path / self.structure['papers'] / '00 - 索引.md'
        
        # 收集所有论文
        papers_dir = self.vault_path / self.structure['papers']
        
        if not papers_dir.exists():
            return
        
        index_lines = [
            "# 📚 论文索引",
            "",
            f"*最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M')}*",
            "",
            "---",
            "",
            "## 所有论文",
            ""
        ]
        
        for md_file in sorted(papers_dir.glob("*.md")):
            if md_file.name == "00 - 索引.md":
                continue
            
            # 提取标题
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if content.startswith('# '):
                    title = content.split('\n')[0][2:].strip()
                    index_lines.append(f"- [[{md_file.stem}|{title}]]")
        
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(index_lines))
        
        print(f"✓ 已更新索引: {index_path.name}")
    
    def _update_concept_graph(self):
        """更新概念图谱"""
        graph_path = self.vault_path / self.structure['concepts'] / '00 - 概念图谱.md'
        
        concepts_dir = self.vault_path / self.structure['concepts']
        
        if not concepts_dir.exists():
            return
        
        graph_lines = [
            "# 🕸️ 概念图谱",
            "",
            f"*最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M')}*",
            "",
            "---",
            "",
            "## 概念列表",
            ""
        ]
        
        for md_file in sorted(concepts_dir.glob("*.md")):
            if md_file.name == "00 - 概念图谱.md":
                continue
            
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if content.startswith('# '):
                    concept = content.split('\n')[0][2:].strip()
                    graph_lines.append(f"- [[{md_file.stem}|{concept}]]")
        
        with open(graph_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(graph_lines))
        
        print(f"✓ 已更新概念图谱: {graph_path.name}")
    
    def _sanitize_filename(self, name: str) -> str:
        """清理文件名"""
        # 移除非法字符
        import re
        name = re.sub(r'[<>:"/\\|?*]', '', name)
        # 截断
        name = name[:200]
        return name


def main():
    parser = argparse.ArgumentParser(description='同步到 Obsidian')
    parser.add_argument('--date', type=str, default=None, 
                       help='日期 (YYYY-MM-DD)')
    parser.add_argument('--all', action='store_true', 
                       help='同步所有已解析论文')
    parser.add_argument('--papers', type=str, default=None, 
                       help='指定论文ID (逗号分隔)')
    parser.add_argument('--vault', type=str, default=None,
                       help='Obsidian vault 路径')
    
    args = parser.parse_args()
    
    # 检查 vault 路径
    vault_path = args.vault or OBSIDIAN_VAULT
    
    if not Path(vault_path).exists():
        print(f"❌ Vault 不存在: {vault_path}")
        print("请在 config.yaml 中配置，或设置 OBSIDIAN_VAULT_PATH 环境变量")
        return 1
    
    print(f"📁 Vault: {vault_path}")
    
    # 解析论文 ID
    paper_ids = None
    if args.papers:
        paper_ids = [p.strip() for p in args.papers.split(',')]
    
    # 同步
    syncer = ObsidianSyncer(vault_path)
    result = syncer.sync(
        date=args.date,
        all_papers=args.all,
        paper_ids=paper_ids
    )
    
    # 输出结果
    print(f"\n✅ 同步完成!")
    print(f"   论文: {result['papers_synced']}")
    print(f"   概念: {result['concepts_synced']}")
    
    if result['errors']:
        print(f"\n⚠️ 错误:")
        for err in result['errors']:
            print(f"   - {err}")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
