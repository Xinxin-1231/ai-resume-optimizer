"""
AI简历优化助手 - 主程序
作者: [你的名字]
项目: ai-resume-optimizer

用法:
    python src/main.py --resume examples/before.txt --jd examples/jd.txt
"""

import argparse
import json
import os
import sys
from pathlib import Path

from agent import ResumeOptimizerAgent
from config import Config


def load_file(filepath: str) -> str:
    """读取文件内容"""
    path = Path(filepath)
    if not path.exists():
        print(f"❌ 文件不存在: {filepath}")
        sys.exit(1)
    return path.read_text(encoding="utf-8")


def print_report(report: dict) -> None:
    """美化打印诊断报告"""
    print("\n" + "=" * 60)
    print("📊 简历诊断报告")
    print("=" * 60)
    
    # 总分
    overall = report.get("overall_score", 0)
    print(f"\n🎯 总分: {overall}/10")
    
    # 维度评分
    print("\n📈 维度评分:")
    scores = report.get("scores", {})
    dimension_names = {
        "structure": "结构完整度",
        "content": "内容质量",
        "jd_match": "JD匹配度",
        "readability": "可读性",
    }
    for key, name in dimension_names.items():
        item = scores.get(key, {})
        score = item.get("score", 0)
        bar = "█" * int(score) + "░" * (10 - int(score))
        print(f"  {name:8s} {bar} {score}/10")
        for issue in item.get("issues", []):
            print(f"    ✗ {issue}")
    
    # Top 3 问题
    print("\n🔥 最需要改进的3个问题:")
    for i, problem in enumerate(report.get("top_3_problems", []), 1):
        print(f"\n  问题{i}: {problem.get('problem', '')}")
        print(f"  📌 原文: {problem.get('evidence', '')}")
        print(f"  ✍️  建议: {problem.get('suggestion', '')}")
        print(f"  💡 原因: {problem.get('reason', '')}")
    
    print("\n" + "=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="AI简历优化助手 - 用LLM诊断和优化你的简历"
    )
    parser.add_argument("--resume", required=True, help="简历文件路径")
    parser.add_argument("--jd", required=True, help="JD文件路径")
    parser.add_argument("--role", default="AI产品经理", help="目标岗位")
    parser.add_argument(
        "--output",
        default=None,
        help="输出JSON文件路径（可选）",
    )
    parser.add_argument(
        "--mode",
        choices=["full", "diagnose", "rewrite"],
        default="full",
        help="模式: full(完整) / diagnose(仅诊断) / rewrite(仅改写)",
    )
    args = parser.parse_args()
    
    # 加载文件
    print("📂 正在加载文件...")
    resume = load_file(args.resume)
    jd = load_file(args.jd)
    
    # 初始化Agent
    print("🤖 初始化AI Agent...")
    config = Config()
    agent = ResumeOptimizerAgent(config)
    
    # 执行诊断
    if args.mode in ("full", "diagnose"):
        print("🔍 正在诊断简历...")
        report = agent.diagnose(resume=resume, jd=jd, target_role=args.role)
        print_report(report)
        
        if args.output:
            Path(args.output).write_text(
                json.dumps(report, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            print(f"✅ 报告已保存到: {args.output}")
    
    # 执行改写
    if args.mode in ("full", "rewrite"):
        print("✍️  正在生成改写建议...")
        rewrites = agent.rewrite_top_problems(
            resume=resume, jd=jd, target_role=args.role
        )
        print("\n📝 STAR改写建议:")
        for i, item in enumerate(rewrites, 1):
            print(f"\n  改写{i}:")
            print(f"  Before: {item['before']}")
            print(f"  After:  {item['after']}")


if __name__ == "__main__":
    main()
