import asyncio
import os

# 模拟 OpenAgents 的协作流程 (Mock for MVP Demo)
# 在实际比赛提交中，这里应该替换为真实的 GRPC/HTTP 调用

class MockAgent:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    async def process(self, input_text):
        print(f"\n[🔄 {self.name} is thinking...]")
        await asyncio.sleep(1) # Simulate network latency
        # 这里在真实环境中会调用 GLM-4.7 API
        if self.name == "Analyst":
            return f"""
# {input_text} 市场分析报告 (Draft)
## 1. 市场概况
{input_text} 市场在 2024 年迎来了爆发式增长...
(此处省略 500 字)
## 2. 结论
很有前景。
"""
        elif self.name == "Critic":
            return "驳回：报告过于简略，缺少具体市场规模数据（TAM/SAM/SOM）。请补充数据。"

async def run_collaboration_demo():
    topic = input("请输入通过 InsightFlow 分析的市场主题 (e.g. 2025 AI PC行业): ")
    
    analyst = MockAgent("Analyst", "Generator")
    critic = MockAgent("Critic", "Reviewer")

    # Round 1: Analyst Generate
    print(f"\n[1] 发送任务给 Analyst: 分析 {topic}")
    draft = await analyst.process(topic)
    print(f"\n📄 Analyst 输出初稿:\n{draft}")

    # Round 2: Critic Review
    print(f"\n[2] 发送初稿给 Critic 进行质检")
    feedback = await critic.process(draft)
    print(f"\n⚖️ Critic 反馈:\n{feedback}")

    # Round 3: Loop (Simply showing the mechanism)
    if "驳回" in feedback:
        print(f"\n[3] 触发自动修正循环 (Self-Healing Loop)...")
        print(f"    Analyst 正在根据 Critic 的意见 '{feedback}' 重新生成报告...")
        # distinct logic would go here
        
    print("\n✅ 演示结束。在完整版 InsightFlow 中，此循环将自动执行直到 Critic 通过。")

if __name__ == "__main__":
    asyncio.run(run_collaboration_demo())
