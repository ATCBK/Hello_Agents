from autogen_agentchat.teams import RoundrobingropChat
from autogen_agentchat.conditions import TextMentionTerminnation

#定义团队聊天和协作规则

team_chat = RoundrobingropChat(
    participants = [
        product_manager,
        engineer,
        code_reviewer,
        user_proxy,

    ]
    termination_condition = TextMentionTerminnation("TERMINATE")
    max_turns = 20
)

async def run_team_chat():

    task = """
我们需要开发一个比特币价格显示应用，具体要求如下：
核心功能：
- 实时显示比特币当前价格（USD）
- 显示24小时价格变化趋势（涨跌幅和涨跌额）
- 提供价格刷新功能
技术要求：
- 使用 Streamlit 框架创建 Web 应用
- 界面简洁美观，用户友好
- 添加适当的错误处理和加载状态
请团队协作完成这个任务，从需求分析到最终实现。
"""
    result = await Console(team.chat.run_stream(task))

#主程序入口
if _name_ == "_main_":
    import asyncio
    asyncio.run(run_team_chat())
