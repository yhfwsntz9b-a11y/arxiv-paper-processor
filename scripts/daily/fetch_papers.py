#!/usr/bin/env python3
"""
ArXiv Paper Fetcher
功能: 从 ArXiv 获取最新论文
使用: python3 fetch_papers.py [--date DATE] [--max MAX] [--categories CATS]
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import xml.etree.ElementTree as ET

try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:
    print("错误: 需要安装 requests")
    print("运行: pip install requests")
    sys.exit(1)

# 配置
ARXIV_API_URL = "http://export.arxiv.org/api/query"
CACHE_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "cache"
DATA_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "papers"


class ArxivFetcher:
    """ArXiv 论文获取器"""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.session = self._create_session()
        
        # 确保目录存在
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    def _create_session(self) -> requests.Session:
        """创建带重试的会话"""
        session = requests.Session()
        
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
    
    def fetch(
        self,
        categories: List[str] = None,
        date_from: str = None,
        date_to: str = None,
        max_results: int = 50,
        keywords: List[str] = None
    ) -> List[Dict]:
        """
        获取 ArXiv 论文
        
        Args:
            categories: 类别列表 (如 ['cs.AI', 'cs.CV'])
            date_from: 开始日期 (YYYY-MM-DD)
            date_to: 结束日期 (YYYY-MM-DD)
            max_results: 最大结果数
            keywords: 关键词列表
        
        Returns:
            论文列表
        """
        # 构建查询
        query = self._build_query(categories, keywords)
        
        # 调用 API
        params = {
            'search_query': query,
            'start': 0,
            'max_results': max_results,
            'sortBy': 'submittedDate',
            'sortOrder': 'descending'
        }
        
        print(f"🔍 查询 ArXiv: {query}")
        print(f"📊 最大结果: {max_results}")
        
        try:
            response = self.session.get(ARXIV_API_URL, params=params, timeout=30)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"❌ API 请求失败: {e}")
            return []
        
        # 解析结果
        papers = self._parse_response(response.text)
        
        # 日期过滤
        if date_from:
            papers = self._filter_by_date(papers, date_from, date_to)
        
        print(f"✅ 获取 {len(papers)} 篇论文")
        
        # 保存到缓存
        self._save_to_cache(papers)
        
        return papers
    
    def _build_query(
        self,
        categories: List[str] = None,
        keywords: List[str] = None
    ) -> str:
        """构建搜索查询"""
        parts = []
        
        # 类别
        if categories:
            cat_query = ' OR '.join([f'cat:{c}' for c in categories])
            parts.append(f'({cat_query})')
        
        # 关键词
        if keywords:
            kw_query = ' OR '.join([f'all:{k}' for k in keywords])
            parts.append(f'({kw_query})')
        
        if not parts:
            return 'all:*'
        
        return ' AND '.join(parts)
    
    def _parse_response(self, xml_text: str) -> List[Dict]:
        """解析 ArXiv API 响应"""
        papers = []
        
        try:
            root = ET.fromstring(xml_text)
        except ET.ParseError as e:
            print(f"❌ XML 解析错误: {e}")
            return []
        
        # 命名空间
        ns = {
            'atom': 'http://www.w3.org/2005/Atom',
            'arxiv': 'http://arxiv.org/schemas/atom'
        }
        
        for entry in root.findall('atom:entry', ns):
            try:
                paper = self._parse_entry(entry, ns)
                papers.append(paper)
            except Exception as e:
                print(f"⚠️ 解析条目失败: {e}")
                continue
        
        return papers
    
    def _parse_entry(self, entry, ns: Dict) -> Dict:
        """解析单篇论文"""
        # 基本信息
        arxiv_id = entry.find('atom:id', ns).text.split('/')[-1]
        title = entry.find('atom:title', ns).text.strip()
        summary = entry.find('atom:summary', ns).text.strip()
        published = entry.find('atom:published', ns).text
        
        # 作者
        authors = []
        for author in entry.findall('atom:author', ns):
            name = author.find('atom:name', ns).text
            authors.append(name)
        
        # 类别
        categories = []
        for cat in entry.findall('atom:category', ns):
            categories.append(cat.get('term'))
        
        # 链接
        pdf_url = None
        abs_url = None
        for link in entry.findall('atom:link', ns):
            href = link.get('href')
            if 'pdf' in link.get('type', ''):
                pdf_url = href
            elif 'html' in link.get('type', ''):
                abs_url = href
        
        # 版本
        version = 'v1'
        if 'v' in arxiv_id:
            version = arxiv_id.split('v')[-1]
        
        return {
            'id': arxiv_id,
            'title': title,
            'authors': authors,
            'abstract': summary,
            'categories': categories,
            'published': published,
            'pdf_url': pdf_url,
            'abs_url': abs_url or f"https://arxiv.org/abs/{arxiv_id}",
            'version': version,
            'fetched_at': datetime.now().isoformat()
        }
    
    def _filter_by_date(
        self,
        papers: List[Dict],
        date_from: str,
        date_to: str = None
    ) -> List[Dict]:
        """按日期过滤论文"""
        filtered = []
        
        from_date = datetime.strptime(date_from, '%Y-%m-%d')
        to_date = datetime.strptime(date_to, '%Y-%m-%d') if date_to else datetime.now()
        
        for paper in papers:
            pub_date = datetime.fromisoformat(paper['published'].replace('Z', '+00:00'))
            pub_date = pub_date.replace(tzinfo=None)
            
            if from_date <= pub_date <= to_date:
                filtered.append(paper)
        
        return filtered
    
    def _save_to_cache(self, papers: List[Dict]):
        """保存到缓存"""
        today = datetime.now().strftime('%Y-%m-%d')
        cache_file = CACHE_DIR / f"arxiv_{today}.json"
        
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(papers, f, indent=2, ensure_ascii=False)
        
        print(f"💾 已缓存到: {cache_file}")


def main():
    parser = argparse.ArgumentParser(description='获取 ArXiv 最新论文')
    parser.add_argument('--date', default=None, help='日期 (YYYY-MM-DD)')
    parser.add_argument('--days', type=int, default=1, help='最近N天')
    parser.add_argument('--max', type=int, default=50, help='最大结果数')
    parser.add_argument('--categories', default='cs.AI,cs.CV,cs.LG', 
                       help='类别 (逗号分隔)')
    parser.add_argument('--keywords', default=None, help='关键词 (逗号分隔)')
    
    args = parser.parse_args()
    
    # 日期处理
    if args.date:
        date_from = args.date
    else:
        date_from = (datetime.now() - timedelta(days=args.days)).strftime('%Y-%m-%d')
    
    # 类别处理
    categories = [c.strip() for c in args.categories.split(',')]
    
    # 关键词处理
    keywords = None
    if args.keywords:
        keywords = [k.strip() for k in args.keywords.split(',')]
    
    # 获取论文
    fetcher = ArxivFetcher()
    papers = fetcher.fetch(
        categories=categories,
        date_from=date_from,
        max_results=args.max,
        keywords=keywords
    )
    
    # 输出统计
    if papers:
        print(f"\n📊 统计:")
        print(f"   总数: {len(papers)}")
        print(f"   类别: {', '.join(set(c for p in papers for c in p['categories'][:3]))}")
        
        print(f"\n📚 最新 5 篇:")
        for i, paper in enumerate(papers[:5], 1):
            print(f"   {i}. [{paper['id']}] {paper['title'][:60]}...")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
