#!/usr/bin/env python3
"""
Zotero 集成
功能: 将论文导入到 Zotero
使用: python3 import.py --paper <arxiv_id> [--collection COLLECTION]
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, Optional

try:
    import requests
except ImportError:
    print("错误: 需要安装 requests")
    print("运行: pip install requests")
    sys.exit(1)

# 配置
ZOTERO_API_URL = "https://api.zotero.org"
DATA_DIR = Path.home() / ".openclaw" / "workspace" / "data" / "papers"


class ZoteroImporter:
    """Zotero 导入器"""
    
    def __init__(self, library_id: str = None, api_key: str = None, 
                 library_type: str = 'user'):
        self.library_id = library_id or os.environ.get('ZOTERO_LIBRARY_ID')
        self.api_key = api_key or os.environ.get('ZOTERO_API_KEY')
        self.library_type = library_type
        
        if not self.library_id or not self.api_key:
            raise ValueError("需要提供 Zotero library_id 和 api_key")
        
        self.headers = {
            'Zotero-API-Version': '3',
            'Zotero-API-Key': self.api_key,
            'Content-Type': 'application/json'
        }
    
    def import_paper(
        self,
        paper: Dict,
        collection: str = None,
        tags: list = None
    ) -> Dict:
        """
        导入论文到 Zotero
        
        Args:
            paper: 论文数据
            collection: 收藏夹名称
            tags: 标签列表
        
        Returns:
            导入结果
        """
        print(f"📚 导入到 Zotero: {paper['title'][:50]}...")
        
        # 构建 Zotero 条目
        item = self._build_item(paper, tags)
        
        # 创建条目
        result = self._create_item(item)
        
        if result.get('success'):
            item_key = result['success']['0']
            print(f"  ✓ 已创建条目: {item_key}")
            
            # 添加到收藏夹
            if collection:
                self._add_to_collection(item_key, collection)
            
            # 关联 PDF
            self._attach_pdf(item_key, paper)
            
            return {
                'success': True,
                'item_key': item_key,
                'message': '导入成功'
            }
        else:
            error = result.get('failed', {}).get('0', {}).get('message', '未知错误')
            print(f"  ❌ 导入失败: {error}")
            return {
                'success': False,
                'error': error
            }
    
    def _build_item(self, paper: Dict, tags: list = None) -> Dict:
        """构建 Zotero 条目"""
        # 提取年份
        pub_date = paper.get('published', '')
        year = pub_date[:4] if pub_date else str(os.path.getctime(DATA_DIR))[:4]
        
        # 构建标签
        item_tags = []
        if tags:
            for tag in tags:
                item_tags.append({'tag': tag})
        
        # 添加类别标签
        for cat in paper.get('categories', [])[:3]:
            item_tags.append({'tag': cat})
        
        # 添加评分标签
        score = paper.get('score')
        if score:
            if score >= 9.0:
                item_tags.append({'tag': '⭐⭐⭐⭐⭐'})
            elif score >= 8.0:
                item_tags.append({'tag': '⭐⭐⭐⭐'})
            elif score >= 7.0:
                item_tags.append({'tag': '⭐⭐⭐'})
        
        # 添加自动标签
        item_tags.append({'tag': 'ArXiv'})
        item_tags.append({'tag': 'Auto-Imported'})
        
        return {
            'itemType': 'journalArticle',
            'title': paper['title'],
            'creators': [
                {'creatorType': 'author', 'name': author}
                for author in paper['authors'][:10]
            ],
            'abstractNote': paper['abstract'],
            'publicationTitle': 'arXiv preprint',
            'date': year,
            'url': paper['abs_url'],
            'extra': f"arXiv ID: {paper['id']}",
            'tags': item_tags
        }
    
    def _create_item(self, item: Dict) -> Dict:
        """创建 Zotero 条目"""
        url = f"{ZOTERO_API_URL}/{self.library_type}s/{self.library_id}/items"
        
        data = json.dumps([item])
        
        response = requests.post(
            url,
            headers=self.headers,
            data=data
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"  ⚠️ API 错误: {response.status_code}")
            print(f"     {response.text[:200]}")
            return {'failed': {'0': {'message': f'HTTP {response.status_code}'}}}
    
    def _add_to_collection(self, item_key: str, collection_name: str):
        """添加条目到收藏夹"""
        # 查找或创建收藏夹
        collection_key = self._get_or_create_collection(collection_name)
        
        if collection_key:
            url = f"{ZOTERO_API_URL}/{self.library_type}s/{self.library_id}/collections/{collection_key}/items"
            
            response = requests.post(
                url,
                headers=self.headers,
                data=json.dumps({'items': [item_key]})
            )
            
            if response.status_code == 204:
                print(f"  ✓ 已添加到收藏夹: {collection_name}")
            else:
                print(f"  ⚠️ 添加到收藏夹失败")
    
    def _get_or_create_collection(self, name: str) -> Optional[str]:
        """获取或创建收藏夹"""
        # 查找现有收藏夹
        url = f"{ZOTERO_API_URL}/{self.library_type}s/{self.library_id}/collections"
        
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            collections = response.json()
            for coll in collections:
                if coll['data']['name'] == name:
                    return coll['data']['key']
        
        # 创建新收藏夹
        create_url = f"{ZOTERO_API_URL}/{self.library_type}s/{self.library_id}/collections"
        
        response = requests.post(
            create_url,
            headers=self.headers,
            data=json.dumps({'name': name, 'parentCollection': None})
        )
        
        if response.status_code == 201:
            key = response.headers.get('Last-Modified-Version')
            # 重新获取 key
            response2 = requests.get(url, headers=self.headers)
            if response2.status_code == 200:
                for coll in response2.json():
                    if coll['data']['name'] == name:
                        return coll['data']['key']
        
        return None
    
    def _attach_pdf(self, item_key: str, paper: Dict):
        """关联 PDF"""
        # 注意: 实际实现需要下载并上传 PDF
        # 这里仅记录信息
        pdf_url = paper.get('pdf_url')
        
        if pdf_url:
            print(f"  📎 PDF 链接: {pdf_url}")
            print(f"  💡 提示: 请手动添加 PDF 或配置自动下载")
    
    def list_collections(self) -> list:
        """列出所有收藏夹"""
        url = f"{ZOTERO_API_URL}/{self.library_type}s/{self.library_id}/collections"
        
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            collections = response.json()
            return [c['data']['name'] for c in collections]
        
        return []


def main():
    parser = argparse.ArgumentParser(description='导入论文到 Zotero')
    parser.add_argument('--paper', required=True, help='ArXiv ID 或论文标题')
    parser.add_argument('--collection', default='ArXiv Daily', 
                       help='目标收藏夹')
    parser.add_argument('--tags', default=None, help='标签 (逗号分隔)')
    parser.add_argument('--list-collections', action='store_true',
                       help='列出所有收藏夹')
    
    args = parser.parse_args()
    
    # 获取配置
    library_id = os.environ.get('ZOTERO_LIBRARY_ID')
    api_key = os.environ.get('ZOTERO_API_KEY')
    
    if not library_id or not api_key:
        print("❌ 缺少 Zotero 配置")
        print("请设置环境变量:")
        print("  export ZOTERO_LIBRARY_ID='your-library-id'")
        print("  export ZOTERO_API_KEY='your-api-key'")
        return 1
    
    # 初始化
    try:
        importer = ZoteroImporter(library_id, api_key)
    except ValueError as e:
        print(f"❌ {e}")
        return 1
    
    # 列出收藏夹
    if args.list_collections:
        collections = importer.list_collections()
        print("📁 Zotero 收藏夹:")
        for coll in collections:
            print(f"  - {coll}")
        return 0
    
    # 加载论文数据
    paper_id = args.paper
    
    # 尝试查找论文
    paper = None
    
    # 从缓存查找
    cache_dir = Path.home() / ".openclaw" / "workspace" / "data" / "papers"
    
    for paper_dir in cache_dir.glob("*/"):
        analysis_file = paper_dir / 'analysis.json'
        if analysis_file.exists():
            with open(analysis_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if data.get('paper_id') == paper_id or paper_id in data.get('title', ''):
                    paper = data
                    break
    
    if not paper:
        print(f"❌ 未找到论文: {paper_id}")
        print("请先运行分析脚本")
        return 1
    
    # 解析标签
    tags = None
    if args.tags:
        tags = [t.strip() for t in args.tags.split(',')]
    
    # 导入
    result = importer.import_paper(paper, args.collection, tags)
    
    if result['success']:
        print(f"\n✅ 导入成功!")
        print(f"   条目 key: {result['item_key']}")
        print(f"   收藏夹: {args.collection}")
    else:
        print(f"\n❌ 导入失败: {result.get('error')}")
        return 1
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
