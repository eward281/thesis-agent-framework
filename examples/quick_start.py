"""快速开始示例"""

import asyncio
from thesis_agent import ThesisConfig, ThesisAgent


async def main():
    """快速开始"""
    print("\n" + "=" * 60)
    print("🚀 本科毕业设计Agent框架 - 快速开始")
    print("=" * 60)
    
    # 步骤1: 创建配置
    print("\n📝 步骤1: 创建论文配置...")
    config = ThesisConfig(
        title="机器学习在医学图像诊断中的应用",
        author="张三",
        school="北京大学",
        department="计算机科学学院",
        major="计算机科学与技术",
        advisor="李教授",
        academic_year="2025-2026",
        language="zh",
        num_chapters=5
    )
    print(f"✅ 论文配置已创建: {config.title}")
    
    # 步骤2: 初始化Agent
    print("\n🤖 步骤2: 初始化Agent...")
    agent = ThesisAgent(config=config)
    print("✅ Agent初始化完成")
    
    # 步骤3: 执行论文生成流程
    print("\n⏳ 步骤3: 执行论文生成流程...")
    result = await agent.run(stage="full")
    
    # 步骤4: 保存结果
    print("\n💾 步骤4: 保存结果...")
    agent.save_results()
    
    # 步骤5: 显示执行历史
    print("\n📊 步骤5: 执行历史")
    print("=" * 60)
    history = agent.get_execution_history()
    for i, record in enumerate(history, 1):
        print(f"\n{i}. 阶段: {record['stage'].upper()}")
        print(f"   状态: {record['status']}")
        print(f"   耗时: {record['duration']:.2f}s")
        print(f"   结果: {record['output']}")
    
    print("\n" + "=" * 60)
    print("✨ 演示完成！")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
