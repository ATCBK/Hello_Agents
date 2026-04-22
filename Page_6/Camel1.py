impot colorama import Fore
from camel.societies import RolePlaying
from camel.untils import print_text_animated

task_prompt="""
创作一本关于"拖延症心理学"的短篇电子书，目标读者是对心理学感兴趣的普通大众。
要求：
1. 内容科学严谨，基于实证研究
2. 语言通俗易懂，避免过多专业术语
"""
print(Fore.YELLOW + f"协作任务:\{task_prompt}\n" )


role_play_session=RolePlaying(
    assistants={
        "Author":{
            "role":"心理学家",
            "personality":"严谨、耐心、善于沟通",
            "skills":["心理学研究","写作","沟通"],
            "knowledge":["心理学理论","实证研究方法","拖延症相关研究"]
        },
        "Editor":{
            "role":"编辑",
            "personality":"细心、负责、善于发现问题",
            "skills":["编辑","校对","沟通"],
            "knowledge":["写作规范","语言表达","心理学基础知识"]
        }
    }
    task_prompt=task_prompt,
    with_task_specify=Flase
    
)
print(Fore.CYAN+f"具体的任务描述:\n{role_play_session.task_prompt}\n")

chat_turn_limit,n = 30,0
input_msg=role_play_session.init_chat()

while n<chat_turn_limit:
    n+=1
    #step方法驱动新的一轮对话
    assistant_response,user_response=role_play_seeion.step(input_msg)
    
    if assistant_response.msg is None or user_response.mag is None:
        break
    
    print_text_animated(Fore.BLUE+f"作家 (AI User):\n\n{user_response.msg.content}\n")
    print_text_animated(Fore.GREEN + f"心理学家 (AIAssistant):\n\n{assistant_response.msg.content}\n")
    
    #检查任务完成标志
    if"<CAMEL_TASK_DONE>" in assistant_response.msg.content:
        print(Fore.MAGENTA + "任务完成！")
        break
    
    input_msg = assistant_reaponse.msg

print(Fore.YELLOW + f"总共进行了 {n} 轮协作对话")
    
