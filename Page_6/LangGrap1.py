from typing import TypedDict,List

class AgentState(TypedDict):
    message: List[str]
    current_task:str
    final_answer:str
    
    
def planner_node(state:AgentState)->AgentState:
    """根据当前任务制定计划并更新状态"""
    current_task=state["current_task"]
    #调用LLM生成计划
    plan =f"针对任务'{current_task}'，我计划首先分析任务需求，然后制定一个详细的步骤计划，最后执行计划并总结结果。
    state["Message"].append(f"制定计划: {plan}")
    #追加消息
    return state

    
    
    