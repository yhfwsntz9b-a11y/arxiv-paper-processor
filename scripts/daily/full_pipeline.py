# Daily Pipeline
# 功能: 完整的每日论文处理流水线
# 使用: python3 full_pipeline.py [--date DATE]

#!/usr/bin/env python3
"""
Daily Paper Processing Pipeline
功能: 完整的每日论文处理流水线
使用: python3 full_pipeline.py [--date DATE] [--dry-run]
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict

# 配置
SCRIPT_DIR = Path(__file__).parent
LOG_DIR = Path.home() / ".openclaw" / "workspace" / "logs"


class PipelineRunner:
    """流水线运行器"""
    
    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.log_file = LOG_DIR / f"pipeline_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        self.results = {
            'started_at': datetime.now().isoformat(),
            'steps': [],
            'errors': []
        }
        
        LOG_DIR.mkdir(parents=True, exist_ok=True)
    
    def run_pipeline(self, date: str = None):
        """运行完整流水线"""
        print("=" * 60)
        print("🚀 启动每日论文处理流水线")
        print("=" * 60)
        print()
        
        if self.dry_run:
            print("🧪 DRY RUN 模式 (不会实际执行)")
            print()
        
        # 步骤 1: 抓取论文
        step1_result = self._run_step(
            "步骤 1/6: 抓取 ArXiv 论文",
            ["python3", str(SCRIPT_DIR / "fetch_papers.py"), "--days", "1"]
        )
        
        if not step1_result['success']:
            print("❌ 流水线失败: 无法获取论文")
            return False
        
        # 步骤 2: 智能初筛
        step2_result = self._run_step(
            "步骤 2/6: 智能初筛",
            ["python3", str(SCRIPT_DIR / "screen_papers.py"), "--min-score", "7.0"]
        )
        
        if not step2_result['success']:
            print("⚠️ 筛选步骤失败，继续后续处理")
        
        # 步骤 3: 深度解析
        step3_result = self._run_step(
            "步骤 3/6: 深度解析高分论文",
            ["python3", str(SCRIPT_DIR.parent / "analyze" / "deep_dive.py"), "--auto"]
        )
        
        # 步骤 4: 术语提取
        step4_result = self._run_step(
            "步骤 4/6: 提取关键术语",
            ["python3", str(SCRIPT_DIR.parent / "analyze" / "extract_concepts.py"), "--all"]
        )
        
        # 步骤 5: 同步到 Obsidian
        step5_result = self._run_step(
            "步骤 5/6: 同步到 Obsidian",
            ["python3", str(SCRIPT_DIR.parent / "obsidian" / "sync.py"), "--today"]
        )
        
        # 步骤 6: 导入到 Zotero (可选)
        step6_result = self._run_step(
            "步骤 6/6: 导入到 Zotero",
            ["python3", str(SCRIPT_DIR.parent / "zotero" / "import.py"), "--batch", "--top", "10"]
        )
        
        # 生成日报
        self._generate_daily_report()
        
        # 输出结果
        print()
        print("=" * 60)
        print("✅ 流水线完成!")
        print("=" * 60)
        print()
        print(f"📊 执行统计:")
        print(f"   成功步骤: {sum(1 for s in self.results['steps'] if s['success'])}/6")
        print(f"   失败步骤: {sum(1 for s in self.results['steps'] if not s['success'])}/6")
        print(f"   日志文件: {self.log_file}")
        print()
        
        # 发送通知 (如果配置了)
        self._send_notification()
        
        return True
    
    def _run_step(self, name: str, command: List[str]) -> Dict:
        """运行单步"""
        print(f"\n📌 {name}")
        print("-" * 40)
        
        step_result = {
            'name': name,
            'command': ' '.join(command),
            'success': False,
            'started_at': datetime.now().isoformat()
        }
        
        if self.dry_run:
            print(f"🧪 模拟执行: {' '.join(command)}")
            step_result['success'] = True
        else:
            try:
                result = subprocess.run(
                    command,
                    capture_output=True,
                    text=True,
                    timeout=300  # 5分钟超时
                )
                
                if result.returncode == 0:
                    print(f"✓ 成功")
                    step_result['success'] = True
                else:
                    print(f"✗ 失败 (exit code: {result.returncode})")
                    print(f"   错误: {result.stderr[:200]}")
                    step_result['error'] = result.stderr
                    self.results['errors'].append({
                        'step': name,
                        'error': result.stderr[:500]
                    })
                
                step_result['stdout'] = result.stdout
                
            except subprocess.TimeoutExpired:
                print(f"✗ 超时 (>5分钟)")
                step_result['error'] = 'Timeout'
                self.results['errors'].append({
                    'step': name,
                    'error': 'Timeout'
                })
                
            except Exception as e:
                print(f"✗ 异常: {e}")
                step_result['error'] = str(e)
                self.results['errors'].append({
                    'step': name,
                    'error': str(e)
                })
        
        step_result['completed_at'] = datetime.now().isoformat()
        self.results['steps'].append(step_result)
        
        # 写入日志
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"{name}\n")
            f.write(f"{'-'*60}\n")
            f.write(f"Command: {' '.join(command)}\n")
            f.write(f"Success: {step_result['success']}\n")
            if 'stdout' in step_result:
                f.write(f"\nOutput:\n{step_result['stdout'][:2000]}\n")
            if 'error' in step_result:
                f.write(f"\nError:\n{step_result['error'][:1000]}\n")
        
        return step_result
    
    def _generate_daily_report(self):
        """生成日报"""
        print("\n📄 生成日报...")
        
        # 这里可以调用 generate_daily.py
        pass
    
    def _send_notification(self):
        """发送通知"""
        # 检查是否需要发送
        success_count = sum(1 for s in self.results['steps'] if s['success'])
        
        if success_count >= 4:  # 大部分成功
            print("📧 发送成功通知...")
            # 实现通知逻辑
        else:
            print("📧 发送失败提醒...")
            # 实现告警逻辑


def main():
    parser = argparse.ArgumentParser(description='运行每日论文处理流水线')
    parser.add_argument('--date', type=str, help='指定日期 (YYYY-MM-DD)')
    parser.add_argument('--dry-run', action='store_true', 
                       help='模拟运行，不实际执行')
    
    args = parser.parse_args()
    
    runner = PipelineRunner(dry_run=args.dry_run)
    success = runner.run_pipeline(date=args.date)
    
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
