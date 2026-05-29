"""
ResumeOptimizerAgent - 简历优化Agent核心
负责编排诊断、JD匹配、改写三个核心任务
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None  # 允许在没装SDK时也能查看代码

from config import Config


class ResumeOptimizerAgent:
    """简历优化Agent"""

    def __init__(self, config: Config):
        self.config = config
        if Anthropic is None:
            raise ImportError(
                "请先安装anthropic SDK: pip install anthropic"
            )
        self.client = Anthropic(api_key=config.api_key)
        self.prompts_dir = Path(__file__).parent.parent / "prompts"

    def _load_prompt(self, filename: str) -> str:
        """加载Prompt模板"""
        path = self.prompts_dir / filename
        return path.read_text(encoding="utf-8")

    def _call_llm(
        self,
        prompt: str,
        temperature: float = 0.3,
        max_tokens: int = 2000,
    ) -> str:
        """调用LLM"""
        response = self.client.messages.create(
            model=self.config.model,
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.content[0].text

    def _extract_json(self, text: str) -> Dict[str, Any]:
        """从LLM输出中提取JSON"""
        # 处理可能的markdown代码块
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]
        
        try:
            return json.loads(text.strip())
        except json.JSONDecodeError as e:
            print(f"⚠️  JSON解析失败: {e}")
            return {"error": "JSON解析失败", "raw": text}

    def diagnose(
        self, resume: str, jd: str, target_role: str = "AI产品经理"
    ) -> Dict[str, Any]:
        """
        简历诊断核心方法
        
        Args:
            resume: 简历内容
            jd: 目标JD
            target_role: 目标岗位
            
        Returns:
            结构化诊断报告
        """
        prompt_template = self._load_prompt("resume_analyzer.txt")
        prompt = prompt_template.format(
            resume=resume,
            jd=jd,
            target_role=target_role,
        )
        
        # 诊断需要稳定，温度调低
        response = self._call_llm(prompt, temperature=0.3, max_tokens=2500)
        return self._extract_json(response)

    def match_jd(self, resume: str, jd: str) -> Dict[str, Any]:
        """JD匹配分析"""
        prompt_template = self._load_prompt("jd_matcher.txt")
        prompt = prompt_template.format(resume=resume, jd=jd)
        response = self._call_llm(prompt, temperature=0.3)
        return self._extract_json(response)

    def rewrite_text(
        self,
        original_text: str,
        context: str = "",
        target_role: str = "AI产品经理",
    ) -> str:
        """单条经历STAR改写"""
        prompt_template = self._load_prompt("optimizer.txt")
        prompt = prompt_template.format(
            original_text=original_text,
            context=context,
            target_role=target_role,
        )
        # 改写需要创意，温度可以高一些
        return self._call_llm(prompt, temperature=0.7).strip()

    def rewrite_top_problems(
        self, resume: str, jd: str, target_role: str = "AI产品经理"
    ) -> List[Dict[str, str]]:
        """诊断后，针对Top问题逐个改写"""
        # 先做诊断
        report = self.diagnose(resume, jd, target_role)
        problems = report.get("top_3_problems", [])
        
        results = []
        for problem in problems:
            original = problem.get("evidence", "")
            if not original:
                continue
            rewritten = self.rewrite_text(
                original_text=original,
                context=problem.get("problem", ""),
                target_role=target_role,
            )
            results.append({"before": original, "after": rewritten})
        return results


# 简单使用示例
if __name__ == "__main__":
    config = Config()
    agent = ResumeOptimizerAgent(config)
    
    test_resume = """
    教育背景: 某大学计算机系 2022-2026
    实习经历: XX公司实习生 2024.7-2024.9
        - 负责公司公众号运营
        - 参与一些数据分析工作
        - 协助产品经理做调研
    技能: Python, Excel, PPT
    """
    
    test_jd = """
    AI产品经理实习生
    要求:
    1. 熟悉LLM应用，有Prompt工程经验
    2. 有数据分析能力，会SQL优先
    3. 良好的沟通和文档撰写能力
    4. 有AI项目或Hackathon经验加分
    """
    
    report = agent.diagnose(test_resume, test_jd)
    print(json.dumps(report, ensure_ascii=False, indent=2))
