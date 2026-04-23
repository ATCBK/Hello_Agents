from typing import TypedDict,List
from langgrap.graph import Graph,END

class AgentState(TypedDict):
    messages: List[str]
    current_task:str
    final_answer:str
    
    
def planner_node(state:AgentState)->AgentState:
    """根据当前任务制定计划并更新状态"""
    current_task=state["current_task"]
    #调用LLM生成计划
    plan =f"针对任步骤务'{current_task}'，我计划首先分析任务需求，然后制定一个详细的计划，最后执行计划并总结结果。
    state["messages"].append(f"制定计划: {plan}")
    #追加消息
    return state

def executor_node(state:AgentState)->AgentState:
    """执行最新的计划并更新状态"""
    latest_plan = state["messages"][-1]
    #执行结果
    result = f"执行计划'{latest_plan}'的结果"
    
    state["messages"].append(result)
    
    return state
    




def should_continue(state:AgentState)->str:
    """条件函数根据条件判断下一步路由"""
    #假设如果消息少于3条，则需要继续规划
    if len(state["message"])<3:
    #返回的字符串需要与添加条件变时定义的键匹配
        return "continue_to_planner"
    else:
        state["final_answer"] = state["message"][-1]
        return "final_answer"


#创建图
workflow = StateGraph(AgentState)
#将函数节点添加到图中

workflow.add_node("planner",planner_node)
workflow.add_node("executor",executor_node)

#设置图的入口节点
workflow.add_entry("planner")

#添加常规变，链接planner和executor
workflow.add_edge("planner",executor)

workflow.add_conditional_edge(
    #初始起点
    "executor",
    should_continue,
    #路由映射将判断函数返回值映射到目标节点
    {
        "continue_to_planner":"planner",
        #如果返回”continue_to_planner“，则路由回planner节点继续规划
        "end_workflow":"END"
        #如果返回”end_workflow“，则路由到END节点结束工作流
    }
)

#编译图
app = workflow.compile()

#执行图
input = {
    "current_task":"分析最近的AI行业新闻","messages":[]
}

for event in app.stream(inputs):
    print(event)


    


    