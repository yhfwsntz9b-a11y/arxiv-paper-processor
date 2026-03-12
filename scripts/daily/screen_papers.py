#!/usr/bin/env python3
"""
智能论文初筛
功能: 使用 AI 对论文进行评分和筛选
使用: python3 screen_papers.py [--min-score SCORE] [--top N]
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Dict

# 配置
DATA_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "papers"
CACHE_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "cache"
MEMORY_DIR = Path.home() / ".openclaw" / "workspace" / "memory"


class PaperScreener:
    """论文智能筛选器"""
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.min_score = self.config.get('min_score', 7.0)
        self.scoring_weights = self.config.get('scoring', {
            'innovation': 0.3,
            'impact': 0.3,
            'readability': 0.2,
            'relevance': 0.2
        })
    
    def screen_papers(
        self,
        papers: List[Dict],
        min_score: float = None,
        top_n: int = None
    ) -> List[Dict]:
        """
        筛选论文
        
        Args:
            papers: 论文列表
            min_score: 最低分数
            top_n: 返回前N篇
        
        Returns:
            筛选后的论文列表（带分数）
        """
        if min_score is None:
            min_score = self.min_score
        
        scored_papers = []
        
        print(f"🔬 正在筛选 {len(papers)} 篇论文...")
        print(f"📊 最低分数: {min_score}")
        
        for paper in papers:
            # 计算分数
            score, breakdown = self._score_paper(paper)
            
            paper['score'] = score
            paper['score_breakdown'] = breakdown
            
            if score >= min_score:
                scored_papers.append(paper)
        
        # 排序
        scored_papers.sort(key=lambda x: x['score'], reverse=True)
        
        # 取前N篇
        if top_n:
            scored_papers = scored_papers[:top_n]
        
        print(f"✅ 筛选完成: {len(scored_papers)}/{len(papers)} 篇通过")
        
        # 保存结果
        self._save_results(scored_papers)
        
        return scored_papers
    
    def _score_paper(self, paper: Dict) -> tuple:
        """
        计算论文分数
        
        返回: (总分, 详细分数)
        """
        # 基于规则评分（实际应使用 LLM）
        scores = {}
        
        # 创新性 (0-10)
        scores['innovation'] = self._score_innovation(paper)
        
        # 影响力 (0-10)
        scores['impact'] = self._score_impact(paper)
        
        # 可读性 (0-10)
        scores['readability'] = self._score_readability(paper)
        
        # 相关性 (0-10)
        scores['relevance'] = self._score_relevance(paper)
        
        # 加权总分
        total = sum(
            scores[k] * self.scoring_weights[k]
            for k in scores
        )
        
        return round(total, 1), scores
    
    def _score_innovation(self, paper: Dict) -> float:
        """评分: 创新性"""
        abstract = paper.get('abstract', '').lower()
        title = paper.get('title', '').lower()
        
        score = 5.0  # 基础分
        
        # 创新性关键词
        innovation_keywords = [
            'novel', 'new', 'first', 'propose', 'introduce',
            'innovative', 'breakthrough', 'state-of-the-art',
            'sota', 'outperform', 'surpass'
        ]
        
        for kw in innovation_keywords:
            if kw in abstract or kw in title:
                score += 0.5
        
        # 方法关键词
        method_keywords = [
            'we propose', 'we introduce', 'we present',
            'we develop', 'we design'
        ]
        
        for kw in method_keywords:
            if kw in abstract:
                score += 0.5
        
        return min(score, 10.0)
    
    def _score_impact(self, paper: Dict) -> float:
        """评分: 影响力"""
        abstract = paper.get('abstract', '').lower()
        categories = paper.get('categories', [])
        
        score = 5.0
        
        # 顶级会议/期刊关键词
        high_impact = [
            'neurips', 'icml', 'iclr', 'cvpr', 'iccv', 'eccv',
            'acl', 'emnlp', 'naacl'
        ]
        
        # 广泛影响领域
        broad_impact = ['general', 'foundational', 'unified', 'versatile']
        
        for kw in high_impact:
            if kw in abstract:
                score += 1.0
        
        for kw in broad_impact:
            if kw in abstract:
                score += 0.5
        
        # 多领域论文
        if len(categories) > 2:
            score += 1.0
        
        return min(score, 10.0)
    
    def _score_readability(self, paper: Dict) -> float:
        """评分: 可读性"""
        abstract = paper.get('abstract', '')
        
        score = 7.0  # 基础分较高
        
        # 摘要长度（适中为佳）
        word_count = len(abstract.split())
        if 100 <= word_count <= 300:
            score += 1.0
        elif word_count < 50:
            score -= 2.0
        elif word_count > 500:
            score -= 1.0
        
        # 清晰度指标
        clarity_markers = [
            'we', 'our', 'this paper', 'in this work'
        ]
        
        for marker in clarity_markers:
            if marker in abstract.lower():
                score += 0.3
        
        # 复杂度惩罚
        complex_words = [
            'hereinafter', 'notwithstanding', 'aforementioned'
        ]
        
        for word in complex_words:
            if word in abstract.lower():
                score -= 0.5
        
        return min(max(score, 0), 10.0)
    
    def _score_relevance(self, paper: Dict) -> float:
        """评分: 相关性"""
        # 这里应该基于用户兴趣
        # 简化实现：检查是否是热门领域
        
        categories = paper.get('categories', [])
        title = paper.get('title', '').lower()
        abstract = paper.get('abstract', '').lower()
        
        score = 5.0
        
        # 热门领域
        hot_topics = [
            'llm', 'large language model', 'transformer',
            'vision-language', 'multimodal', 'diffusion',
            'generative ai', 'gpt', 'claude'
        ]
        
        for topic in hot_topics:
            if topic in title or topic in abstract:
                score += 1.0
        
        # 相关类别
        relevant_cats = ['cs.AI', 'cs.LG', 'cs.CL', 'cs.CV']
        for cat in categories:
            if cat in relevant_cats:
                score += 0.5
        
        return min(score, 10.0)
    
    def _save_results(self, papers: List[Dict]):
        """保存筛选结果"""
        today = datetime.now().strftime('%Y-%m-%d')
        
        # 保存完整结果
        output_file = DATA_DIR / f"screened_{today}.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(papers, f, indent=2, ensure_ascii=False)
        
        # 生成日报
        self._generate_daily_report(papers, today)
        
        print(f"💾 已保存: {output_file}")
    
    def _generate_daily_report(self, papers: List[Dict], date: str):
        """生成每日推荐报告"""
        report_lines = [
            f"# 📅 每日 ArXiv 推荐 ({date})",
            "",
            f"*共筛选 {len(papers)} 篇高分论文*",
            "",
            "---",
            "",
            "## 🔥 高分推荐 (Score ≥ 8.0)",
            ""
        ]
        
        # 高分论文
        high_scores = [p for p in papers if p['score'] >= 8.0]
        for i, paper in enumerate(high_scores[:10], 1):
            report_lines.extend([
                f"### {i}. {paper['title']}",
                "",
                f"**评分**: {paper['score']}/10 | **类别**: {', '.join(paper['categories'][:2])}",
                "",
                f"**作者**: {', '.join(paper['authors'][:3])}",
                "",
                f"**摘要**: {paper['abstract'][:200]}...",
                "",
                f"**链接**: [arXiv]({paper['abs_url']})",
                "",
                "---",
                ""
            ])
        
        # 其他推荐
        if len(papers) > len(high_scores):
            report_lines.extend([
                "## 💡 其他推荐",
                ""
            ])
            
            for paper in papers[len(high_scores):len(high_scores)+5]:
                report_lines.extend([
                    f"- **{paper['title']}** ({paper['score']}/10)",
                    f"  - {paper['abstract'][:100]}...",
                    ""
                ])
        
        # 保存报告
        report_file = MEMORY_DIR / f"daily-papers-{date}.md"
        MEMORY_DIR.mkdir(parents=True, exist_ok=True)
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))
        
        print(f"📄 日报已生成: {report_file}")


def main():
    parser = argparse.ArgumentParser(description='智能筛选 ArXiv 论文')
    parser.add_argument('--min-score', type=float, default=7.0, 
                       help='最低分数 (默认: 7.0)')
    parser.add_argument('--top', type=int, default=None, 
                       help='只保留前N篇')
    parser.add_argument('--input', type=str, default=None, 
                       help='输入文件 (默认: 今日缓存)')
    
    args = parser.parse_args()
    
    # 加载论文
    if args.input:
        with open(args.input, 'r', encoding='utf-8') as f:
            papers = json.load(f)
    else:
        # 从缓存加载
        today = datetime.now().strftime('%Y-%m-%d')
        cache_file = CACHE_DIR / f"arxiv_{today}.json"
        
        if not cache_file.exists():
            print(f"❌ 未找到今日缓存: {cache_file}")
            print("请先运行: python3 fetch_papers.py")
            return 1
        
        with open(cache_file, 'r', encoding='utf-8') as f:
            papers = json.load(f)
    
    # 筛选
    screener = PaperScreener()
    results = screener.screen_papers(
        papers,
        min_score=args.min_score,
        top_n=args.top
    )
    
    # 输出结果
    if results:
        print(f"\n🔥 Top 5 推荐:")
        for i, paper in enumerate(results[:5], 1):
            breakdown = paper['score_breakdown']
            print(f"\n{i}. [{paper['score']}/10] {paper['title'][:50]}...")
            print(f"   创新:{breakdown['innovation']:.1f} "
                  f"影响:{breakdown['impact']:.1f} "
                  f"可读:{breakdown['readability']:.1f} "
                  f"相关:{breakdown['relevance']:.1f}")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
