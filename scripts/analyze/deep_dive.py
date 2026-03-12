#!/usr/bin/env python3
"""
论文深度解析
功能: 对单篇论文进行完整解析
使用: python3 deep_dive.py --paper <arxiv_id> [--depth detailed]
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional

# 配置
DATA_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "papers"
MEMORY_DIR = Path.home() / ".openclaw" / "workspace" / "memory"


class PaperAnalyzer:
    """论文深度分析器"""
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.depth = self.config.get('depth', 'detailed')
    
    def analyze(
        self,
        paper: Dict,
        depth: str = 'detailed',
        language: str = 'zh-CN'
    ) -> Dict:
        """
        分析论文
        
        Args:
            paper: 论文数据
            depth: 分析深度 (quick/detailed/comprehensive)
            language: 输出语言
        
        Returns:
            分析结果
        """
        print(f"📖 正在深度解析: {paper['title'][:50]}...")
        
        result = {
            'paper_id': paper['id'],
            'title': paper['title'],
            'analyzed_at': datetime.now().isoformat(),
            'depth': depth,
            'language': language
        }
        
        # 1. 提取基本信息
        print("[1/6] 提取元信息...")
        result['metadata'] = self._extract_metadata(paper)
        
        # 2. 生成快速摘要
        print("[2/6] 生成摘要...")
        result['summary'] = self._generate_summary(paper, language)
        
        # 3. 解析技术架构
        print("[3/6] 分析技术架构...")
        result['architecture'] = self._analyze_architecture(paper)
        
        # 4. 解读实验结果
        print("[4/6] 解读实验结果...")
        result['experiments'] = self._analyze_experiments(paper)
        
        # 5. 提取关键术语
        print("[5/6] 提取术语...")
        result['concepts'] = self._extract_concepts(paper)
        
        # 6. 生成总结
        print("[6/6] 生成总结...")
        result['conclusion'] = self._generate_conclusion(paper)
        
        print("✅ 解析完成!")
        
        # 保存结果
        self._save_analysis(result)
        
        return result
    
    def _extract_metadata(self, paper: Dict) -> Dict:
        """提取元信息"""
        return {
            'arxiv_id': paper['id'],
            'title': paper['title'],
            'authors': paper['authors'],
            'categories': paper['categories'],
            'published': paper['published'],
            'pdf_url': paper['pdf_url'],
            'abstract': paper['abstract'],
            'version': paper.get('version', 'v1')
        }
    
    def _generate_summary(self, paper: Dict, language: str) -> Dict:
        """生成摘要"""
        # 简化实现 - 实际应使用 LLM
        abstract = paper.get('abstract', '')
        
        # 一句话总结
        sentences = abstract.split('.')
        one_sentence = sentences[0].strip() if sentences else abstract[:200]
        
        # 关键点
        key_points = []
        
        # 检测问题
        if 'problem' in abstract.lower():
            key_points.append('解决特定问题')
        
        # 检测方法
        if 'propose' in abstract.lower() or 'present' in abstract.lower():
            key_points.append('提出新方法')
        
        # 检测贡献
        if 'outperform' in abstract.lower() or 'sota' in abstract.lower():
            key_points.append('性能超越SOTA')
        
        return {
            'one_sentence': one_sentence,
            'key_points': key_points,
            'target_audience': '研究者和开发者',
            'reading_time': '约 15-30 分钟'
        }
    
    def _analyze_architecture(self, paper: Dict) -> Dict:
        """分析技术架构"""
        abstract = paper.get('abstract', '')
        
        # 检测方法类型
        methods = []
        
        method_keywords = {
            'transformer': 'Transformer 架构',
            'attention': '注意力机制',
            'cnn': '卷积神经网络',
            'gan': '生成对抗网络',
            'diffusion': '扩散模型',
            'bert': '预训练 BERT',
            'gpt': 'GPT 系列',
            'vae': '变分自编码器',
            'reinforcement': '强化学习',
            'meta-learning': '元学习',
            'few-shot': '少样本学习',
            'zero-shot': '零样本学习'
        }
        
        abstract_lower = abstract.lower()
        for kw, method in method_keywords.items():
            if kw in abstract_lower:
                methods.append(method)
        
        # 检测组件
        components = []
        
        if 'encoder' in abstract_lower:
            components.append('编码器')
        if 'decoder' in abstract_lower:
            components.append('解码器')
        if 'backbone' in abstract_lower:
            components.append('骨干网络')
        if 'head' in abstract_lower:
            components.append('预测头')
        
        return {
            'methods': methods if methods else ['通用深度学习'],
            'components': components if components else ['神经网络模型'],
            'architecture_type': '深度学习模型' if methods else '传统方法',
            'complexity': '高' if len(methods) > 2 else '中'
        }
    
    def _analyze_experiments(self, paper: Dict) -> Dict:
        """分析实验"""
        abstract = paper.get('abstract', '')
        
        # 检测数据集
        datasets = []
        
        dataset_keywords = {
            'imagenet': 'ImageNet',
            'coco': 'COCO',
            'wikitext': 'WikiText',
            'glue': 'GLUE',
            'squad': 'SQuAD',
            'mnli': 'MNLI',
            'arxiv': 'ArXiv',
            'laion': 'LAION',
            'pile': 'The Pile'
        }
        
        abstract_lower = abstract.lower()
        for kw, name in dataset_keywords.items():
            if kw in abstract_lower:
                datasets.append(name)
        
        # 检测评估指标
        metrics = []
        
        metric_keywords = {
            'accuracy': '准确率',
            'precision': '精确率',
            'recall': '召回率',
            'f1': 'F1分数',
            'bleu': 'BLEU',
            'rouge': 'ROUGE',
            'perplexity': '困惑度',
            'auc': 'AUC'
        }
        
        for kw, name in metric_keywords.items():
            if kw in abstract_lower:
                metrics.append(name)
        
        return {
            'datasets': datasets if datasets else ['未明确提及'],
            'metrics': metrics if metrics else ['未明确提及'],
            'baseline_comparison': '有' if 'compare' in abstract_lower or 'baseline' in abstract_lower else '不确定'
        }
    
    def _extract_concepts(self, paper: Dict) -> Dict:
        """提取关键概念"""
        abstract = paper.get('abstract', '')
        title = paper.get('title', '')
        
        # 核心概念
        core_concepts = []
        
        concept_keywords = {
            # 基础概念
            'transformer': 'Transformer',
            'attention': '注意力机制',
            'neural': '神经网络',
            'deep learning': '深度学习',
            'machine learning': '机器学习',
            
            # 具体技术
            'embedding': '嵌入表示',
            'token': 'Token',
            'positional encoding': '位置编码',
            'self-attention': '自注意力',
            'cross-attention': '跨注意力',
            'layer normalization': '层归一化',
            
            # 应用
            'nlp': '自然语言处理',
            'cv': '计算机视觉',
            'multimodal': '多模态',
            'vision language': '视觉语言',
            'image generation': '图像生成',
            'text generation': '文本生成'
        }
        
        text = (title + ' ' + abstract).lower()
        
        for kw, concept in concept_keywords.items():
            if kw in text:
                core_concepts.append(concept)
        
        # 难度评级
        difficulty = '中'
        advanced_concepts = ['transformer', 'diffusion', 'meta-learning']
        if any(ac in text for ac in advanced_concepts):
            difficulty = '高'
        
        return {
            'core_concepts': list(set(core_concepts)),
            'difficulty': difficulty,
            'prerequisites': ['深度学习基础', '机器学习基础'],
            'related_fields': ['人工智能', '计算机科学']
        }
    
    def _generate_conclusion(self, paper: Dict) -> Dict:
        """生成结论"""
        abstract = paper.get('abstract', '')
        
        # 主要贡献
        contributions = []
        
        if 'propose' in abstract.lower() or 'present' in abstract.lower():
            contributions.append('提出新方法或模型')
        
        if 'outperform' in abstract.lower() or 'surpass' in abstract.lower():
            contributions.append('性能达到或超越现有方法')
        
        if 'show' in abstract.lower() or 'demonstrate' in abstract.lower():
            contributions.append('展示有效性和优越性')
        
        # 潜在应用
        applications = []
        
        if 'text' in abstract.lower() or 'language' in abstract.lower():
            applications.append('文本处理')
        
        if 'image' in abstract.lower() or 'vision' in abstract.lower():
            applications.append('图像处理')
        
        if 'speech' in abstract.lower() or 'audio' in abstract.lower():
            applications.append('语音处理')
        
        return {
            'main_contributions': contributions if contributions else ['提出新方法'],
            'potential_applications': applications if applications else ['通用'],
            'limitations': ['具体局限需阅读原文'],
            'future_work': ['未来工作需阅读原文']
        }
    
    def _save_analysis(self, result: Dict):
        """保存分析结果"""
        paper_id = result['paper_id']
        
        # 保存到 papers 目录
        output_dir = DATA_DIR / paper_id.replace('.', '_')
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 保存 JSON
        json_file = output_dir / 'analysis.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        # 保存 Markdown
        md_file = output_dir / 'analysis.md'
        self._save_markdown(result, md_file)
        
        print(f"💾 已保存到: {output_dir}")
    
    def _save_markdown(self, result: Dict, filepath: Path):
        """保存为 Markdown 格式"""
        md_lines = [
            f"# 📖 {result['title']}",
            "",
            f"*ArXiv ID: {result['paper_id']}* | "
            f"*分析时间: {result['analyzed_at'][:10]}* | "
            f"*深度: {result['depth']}*",
            "",
            "---",
            "",
            "## 📋 元信息",
            "",
            f"- **标题**: {result['metadata']['title']}",
            f"- **作者**: {', '.join(result['metadata']['authors'][:5])}",
            f"- **类别**: {', '.join(result['metadata']['categories'])}",
            f"- **发布时间**: {result['metadata']['published'][:10]}",
            f"- **PDF**: [下载]({result['metadata']['pdf_url']})",
            "",
            "## 📝 一句话总结",
            "",
            result['summary']['one_sentence'],
            "",
            "### 关键要点",
            ""
        ]
        
        for point in result['summary']['key_points']:
            md_lines.append(f"- {point}")
        
        md_lines.extend([
            "",
            "## 🏗️ 技术架构",
            "",
            f"**方法**: {', '.join(result['architecture']['methods'])}",
            "",
            f"**组件**: {', '.join(result['architecture']['components'])}",
            "",
            f"**类型**: {result['architecture']['architecture_type']}",
            f"**复杂度**: {result['architecture']['complexity']}",
            "",
            "## 🧪 实验",
            "",
            f"**数据集**: {', '.join(result['experiments']['datasets'])}",
            "",
            f"**评估指标**: {', '.join(result['experiments']['metrics'])}",
            "",
            f"**基线对比**: {result['experiments']['baseline_comparison']}",
            "",
            "## 🏷️ 核心概念",
            ""
        ])
        
        for concept in result['concepts']['core_concepts']:
            md_lines.append(f"- {concept}")
        
        md_lines.extend([
            "",
            f"**难度**: {result['concepts']['difficulty']}",
            "",
            "## ✨ 总结",
            "",
            "### 主要贡献",
            ""
        ])
        
        for contrib in result['conclusion']['main_contributions']:
            md_lines.append(f"- {contrib}")
        
        md_lines.extend([
            "",
            "### 潜在应用",
            ""
        ])
        
        for app in result['conclusion']['potential_applications']:
            md_lines.append(f"- {app}")
        
        md_lines.extend([
            "",
            "---",
            "",
            f"*分析生成于 {result['analyzed_at'][:19]}*"
        ])
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('\n'.join(md_lines))


def main():
    parser = argparse.ArgumentParser(description='深度解析 ArXiv 论文')
    parser.add_argument('--paper', required=True, help='ArXiv ID')
    parser.add_argument('--depth', choices=['quick', 'detailed', 'comprehensive'],
                       default='detailed', help='分析深度')
    parser.add_argument('--language', default='zh-CN', help='输出语言')
    
    args = parser.parse_args()
    
    # 尝试加载论文数据
    paper_id = args.paper
    
    # 尝试从缓存加载
    cache_files = list(DATA_DIR.glob(f"screened_*.json"))
    paper = None
    
    for cf in cache_files:
        with open(cf, 'r', encoding='utf-8') as f:
            papers = json.load(f)
            for p in papers:
                if p['id'] == paper_id:
                    paper = p
                    break
            if paper:
                break
    
    if not paper:
        # 尝试从 fetch 缓存加载
        from pathlib import Path
        cache_dir = Path.home() / ".openclaw" / "workspace" / "data" / "cache"
        for cf in cache_dir.glob("arxiv_*.json"):
            with open(cf, 'r', encoding='utf-8') as f:
                papers = json.load(f)
                for p in papers:
                    if p['id'] == paper_id:
                        paper = p
                        break
                if paper:
                    break
    
    if not paper:
        print(f"❌ 未找到论文: {paper_id}")
        print("请先运行: python3 fetch_papers.py")
        return 1
    
    # 分析
    analyzer = PaperAnalyzer()
    result = analyzer.analyze(
        paper=paper,
        depth=args.depth,
        language=args.language
    )
    
    print(f"\n✅ 分析完成!")
    print(f"📁 结果保存在: {DATA_DIR}/{paper_id.replace('.', '_')}/")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
