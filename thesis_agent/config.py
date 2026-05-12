"""配置管理模块"""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum


class WritingStyle(Enum):
    """写作风格"""
    FORMAL = "formal"  # 正式学术风格
    SEMI_FORMAL = "semi_formal"  # 半正式
    NARRATIVE = "narrative"  # 叙述风格


class AcademicFormat(Enum):
    """学术格式"""
    GB_T = "GB/T"  # 中国国标
    APA = "APA"  # 美式
    MLA = "MLA"  # MLA格式
    CHICAGO = "Chicago"  # 芝加哥格式


@dataclass
class AgentConfig:
    """Agent配置"""
    llm_provider: str = "openai"  # LLM提供商
    model_name: str = "gpt-4"  # 模型名称
    api_key: Optional[str] = None  # API密钥
    temperature: float = 0.7  # 温度参数
    max_tokens: int = 2000  # 最大输出token数
    timeout: int = 30  # 超时时间(秒)


@dataclass
class ThesisConfig:
    """论文配置"""
    # 基础信息
    title: str  # 论文题目
    author: str  # 作者
    school: str  # 学校
    department: Optional[str] = None  # 学院
    major: Optional[str] = None  # 专业
    advisor: Optional[str] = None  # 指导教师
    academic_year: str = "2025-2026"  # 学年
    
    # 论文格式
    language: str = "zh"  # 语言 (zh/en)
    citation_format: AcademicFormat = AcademicFormat.GB_T  # 引文格式
    writing_style: WritingStyle = WritingStyle.FORMAL  # 写作风格
    num_chapters: int = 5  # 章节数
    
    # 质量控制
    enable_plagiarism_check: bool = True  # 启用重复率检查
    plagiarism_threshold: float = 0.15  # 重复率阈值
    enable_grammar_check: bool = True  # 启用语法检查
    min_quality_score: float = 0.7  # 最小质量评分
    
    # Agent配置
    agent_config: AgentConfig = field(default_factory=AgentConfig)
    
    # 输出配置
    output_dir: str = "thesis_output"  # 输出目录
    save_intermediate: bool = True  # 保存中间结果
