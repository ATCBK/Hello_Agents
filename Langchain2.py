from typing import TypedDict,Annotated
from langgraph.message import add_message

class SearchState(TypedDict):
    messages: Annotated[list,add_message]
    user_query:str
    search_query:str
    search_results:list[str]
    final_answer:str
    step:str
    

import os
from dotenv import load_dotenv
from langchain_core.message import ChatOpenAI
from langchain_core.message import HumanMessage.SystemMessage
from tavily import TavilyClinet

#加载env中的环境变量

#初始化模型
#我们将使用这个llm实例来驱动所有节点的智能
llm = ChatOpenAI(
    model = os.getenv("LLM_model_ID","gpt-3.5-turbo"),
    api_key = os.getenv("OPENAI_API_KEY"),
    base_url = os.getenv("OPENAI_API_BASE_URL","https://api.openai.com/v1") 
    temperature = 0.7,
)

tavily_clinet = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def understand_qureyy_node(state:SearchState)->dict:
    #步骤一 理解用户并查询关键词
    user_message = state["message"][-1].content
    understand_prompt =f"""分析用户查询"{user_message}
    请完成两个任务：
    1.简洁总结用户想要了解什么
    2.生成最适合搜索引擎的关键词  
    """
    
    response = llm.invoke([SystemMessage(content = understand_prompt)])
    responese_text = reponse.content
    
    #解析LLM的输出：提取搜索关键词
    search_query = user_message
    if "搜索词：" in reaponse_text:
        search_query = response_text.split("搜索词：")[1].strip
        
        
        return{
            "user_query":response_text,
            "search_query":search_query,
            "step":understood,
            "messages":[AIMesage(content=f"我将为你搜索：{searc_query}")]
            
            
        }
def tavily_search_node(state:SearchState)->dict:
    """步骤2：使用Tavily API进行真实搜索"""
    
    search_query = state["search_query"]
    try:
        print(f"正在搜索")
        responese = tavily_client.search(
            query = search_query,search_depth="basic",max_results=5,
            include_answer=True
        )
        return{
            "search_result":f"搜索失败：{e}",
            "step":"serached",
            "messages":[AIMessage(content="搜索完成")]
        }
        #处理和格式化处理结果
        search_result = 1
        return{
            "search_result":"search_results",
            "step":"searched",
            "messages":[AIMessage(content = "搜索遇到的问题")]
        }

#回答节点
def  generate_answer_node(state:SearhState)->dict:
    if state["step"] == "search_failed":
        #如果搜索失败，执行回退策略，基于LLM自身知识回答
        fallback_prompt = f"搜索API暂时不可以用请基于你的知识回答问题：\n用户问题：{
            state["user_query"]}"
        response = llm.invoke([SystemMessage(content=fallback_prompt)])
        
    else:
        answer_prompt = f"""基于以下搜索结果为用户提供完整、准确的答案：
用户问题：{state['user_query']}
搜索结果：\n{state['search_results']}
请综合搜索结果，提供准确、有用的回答..."""
        response = llm.invoke([SystemMessage(content=answer_prompt)])
        
        return{
            "final_answer":response.content,
            "step":"completed",
            "messages":[AIMessage(content = response.content)]
        }
        
        
from langgrap.grap import StateGraph,START,END
from langgrap.checkpoint.memory import InMemorySaver

def create_search_assistant():
    workflow = StateGraph(searchState)
    
    #添加节点
    workflow.add_node("understand",understand_query_node)
    workflow.add_node("search",tavily_search_node)
    workflow.add_node("answer",generate_anwer_node)
    
    
    #设置线性流程 
    workflow.add_edge(STRT,"understand")
    workflow.add_edge("understand","search")
    workflow.add_edge("search","answer")
    workflow.add_edge("answer",END)
    
    #编译图
    memory = InMemorySaver()
    app = workflow.compile(checkpointer = memory)
    return app
       
    

        
        
    