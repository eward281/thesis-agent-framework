# 本科毕业设计AI Agent框架

一个完整的、生产级别的AI Agent框架，用于自动化生成、审核和优化本科毕业设计论文。

## 🌟 主要特性

- ✅ **完整的写作流程**: 从选题→文献→大纲→写作→审核
- ✅ **模块化设计**: 各功能独立，易于扩展
- ✅ **异步执行**: 支持高效的并行处理
- ✅ **质量控制**: 内置语法、格式、重复率检查
- ✅ **灵活配置**: 支持多种学科、学校格式
- ✅ **进度追踪**: 实时显示完成进度
- ✅ **详细日志**: 完整的执行记录和错误追踪

## 📋 框架结构

```
thesis-agent-framework/
├── thesis_agent/              # 核心包
│   ├── __init__.py
│   ├── config.py             # 配置管理
│   ├── core.py               # 核心ThesisAgent类
│   └── agents/               # 子Agent模块
│       ├── research.py       # 📚 文献研究Agent
│       ├── outline.py        # 📑 大纲生成Agent
│       ├── writing.py        # ✍️ 论文写作Agent
│       └── review.py         # ✅ 质量审核Agent
├── examples/
│   └── quick_start.py        # 快速开始示例
├── requirements.txt          # 依赖列表
└── README.md                 # 项目文档
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行示例

```bash
python examples/quick_start.py
```

### 3. 使用框架

```python
import asyncio
from thesis_agent import ThesisConfig, ThesisAgent

async def main():
    # 创建配置
    config = ThesisConfig(
        title="你的论文题目",
        author="你的名字",
        school="你的学校"
    )
    
    # 创建Agent
    agent = ThesisAgent(config=config)
    
    # 执行完整流程
    result = await agent.run(stage="full")
    
    # 保存结果
    agent.save_results()

if __name__ == "__main__":
    asyncio.run(main())
```

## 🎯 核心功能

| Agent | 功能 | 状态 |
|------|------|------|
| **ResearchAgent** | 文献检索、关键词提取、综述生成 | ✅ 基础实现 |
| **OutlineAgent** | 自动生成论文结构、分章节规划 | ✅ 基础实现 |
| **WritingAgent** | 智能生成论文内容、多轮迭代 | ✅ 基础实现 |
| **ReviewAgent** | 语法检查、重复率检查、格式验证 | ✅ 基础实现 |

## 📝 配置说明

### 基础配置

```python
config = ThesisConfig(
    title="论文题目",              # 必需
    author="作者名字",            # 必需
    school="学校名称",            # 必需
    department="学院名称",        # 可选
    major="专业名称",             # 可选
    advisor="指导教师",           # 可选
)
```

### 高级配置

```python
from thesis_agent import WritingStyle, AcademicFormat

config = ThesisConfig(
    # ... 基础配置 ...
    language="zh",                              # 中文
    citation_format=AcademicFormat.GB_T,       # 引文格式
    writing_style=WritingStyle.FORMAL,         # 写作风格
    num_chapters=5,                             # 章节数
    enable_plagiarism_check=True,              # 启用重复率检查
    plagiarism_threshold=0.15,                 # 重复率阈值
)
```

## 🔄 执行流程

```
输入配置
   ↓
文献研究 (ResearchAgent)
   ↓
大纲生成 (OutlineAgent)
   ↓
论文写作 (WritingAgent)
   ↓
质量审核 (ReviewAgent)
   ↓
生成输出 (thesis_output目录)
```

## 📊 输出文件

执行后会生成以下文件：

```
thesis_output/
├── execution_history_*.json    # 执行历史
├── thesis_result.json          # 最终结果
├── thesis_final.md             # 最终论文
├── outline.md                  # 论文大纲
└── review_report.txt           # 审核报告
```

## 🔧 下一步计划

- [ ] 集成真实LLM API (OpenAI, Anthropic等)
- [ ] 添加ArXiv论文搜索功能
- [ ] 实现引文管理系统
- [ ] 支持PDF/DOCX导出
- [ ] Web界面
- [ ] 数据库持久化

## 📚 相关资源

- [LangChain文档](https://python.langchain.com/)
- [OpenAI API文档](https://platform.openai.com/docs/)
- [ArXiv API](https://arxiv.org/help/api/)

## 📄 许可证

MIT License

## 👨‍💼 作者

**eward281**

## 🤝 贡献

欢迎提交Issues和Pull Requests！
