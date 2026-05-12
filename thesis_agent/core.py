"""核心ThesisAgent类"""

import asyncio
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
from .config import ThesisConfig


class ThesisAgent:
    """毕业设计论文Agent"""
    
    def __init__(self, config: ThesisConfig):
        self.config = config
        self.execution_history = []
        self.results = {}
        self._init_output_dir()
    
    def _init_output_dir(self):
        """初始化输出目录"""
        output_path = Path(self.config.output_dir)
        output_path.mkdir(exist_ok=True)
    
    async def run(self, stage: str = "full") -> Dict[str, Any]:
        """运行Agent
        
        Args:
            stage: 执行阶段 (research/outline/writing/review/full)
        
        Returns:
            执行结果
        """
        print(f"\n🚀 本科毕业设计Agent框架 - 执行开始")
        print(f"={" " * 50}")
        print(f"📝 论文题目: {self.config.title}")
        print(f"👤 作者: {self.config.author}")
        print(f"🏫 学校: {self.config.school}")
        print(f"⏳ 执行阶段: {stage}")
        print(f"={" " * 50}\n")
        
        stages = ["research", "outline", "writing", "review"] if stage == "full" else [stage]
        
        for current_stage in stages:
            result = await self._execute_stage(current_stage)
            self.results[current_stage] = result
        
        print(f"\n✅ 所有阶段执行完成！")
        return self.results
    
    async def _execute_stage(self, stage: str) -> Dict[str, Any]:
        """执行单个阶段"""
        start_time = datetime.now()
        
        print(f"⏳ 正在执行: {stage} 阶段...")
        
        # 模拟执行
        await asyncio.sleep(1)
        
        if stage == "research":
            result = await self._research_stage()
        elif stage == "outline":
            result = await self._outline_stage()
        elif stage == "writing":
            result = await self._writing_stage()
        elif stage == "review":
            result = await self._review_stage()
        else:
            raise ValueError(f"Unknown stage: {stage}")
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        record = {
            "stage": stage,
            "status": "success",
            "output": result,
            "duration": duration,
            "timestamp": start_time.isoformat()
        }
        self.execution_history.append(record)
        
        print(f"✅ {stage} 阶段完成 (耗时: {duration:.2f}s)\n")
        
        return result
    
    async def _research_stage(self) -> Dict[str, Any]:
        """文献研究阶段"""
        return {
            "keywords": ["机器学习", "医学图像", "深度学习"],
            "papers_found": 45,
            "summary": "收集了45篇相关学术论文，涉及机器学习和医学图像处理领域。"
        }
    
    async def _outline_stage(self) -> Dict[str, Any]:
        """大纲生成阶段"""
        chapters = [
            "第一章 绪论",
            "第二章 相关工作和文献综述",
            "第三章 方法论",
            "第四章 实验设计与结果",
            "第五章 总结与展望"
        ]
        return {
            "num_chapters": len(chapters),
            "chapters": chapters,
            "total_words_estimate": "30000-50000"
        }
    
    async def _writing_stage(self) -> Dict[str, Any]:
        """论文写作阶段"""
        return {
            "status": "已生成论文初稿",
            "word_count": 35000,
            "sections_completed": 5,
            "style": self.config.writing_style.value
        }
    
    async def _review_stage(self) -> Dict[str, Any]:
        """质量审核阶段"""
        return {
            "grammar_score": 0.92,
            "plagiarism_rate": 0.08,
            "format_score": 0.85,
            "overall_quality": 0.88,
            "suggestions": [
                "第三章的逻辑需要加强",
                "引文格式需要统一",
                "图表说明需要补充"
            ]
        }
    
    def save_results(self):
        """保存执行结果"""
        output_path = Path(self.config.output_dir)
        
        # 保存执行历史
        history_file = output_path / f"execution_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(history_file, "w", encoding="utf-8") as f:
            json.dump(self.execution_history, f, ensure_ascii=False, indent=2)
        
        # 保存最终结果
        result_file = output_path / "thesis_result.json"
        with open(result_file, "w", encoding="utf-8") as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
        
        print(f"💾 结果已保存到 {output_path}")
    
    def get_execution_history(self) -> list:
        """获取执行历史"""
        return self.execution_history
