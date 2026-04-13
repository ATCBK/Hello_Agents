from autogen_ext.models.openai import OpenAIChatCompletionClient

def crate_openai_model_client():
    """创建配置客户端"""
    return OpenAIChatCompletionClient(
        mode = os.getenv("LLM_Model_ID", "gpt-4")
        api_key = os.getenv("OPENAI_API_KEY", "")
        base_url = os.getenv("LLM_Base_url","https://api.openai.com/v1")
    )






def create_product_manager(model_client):
    """创建产品经理智能体"""
    system_message = """
你的核心职责包括：
1. **需求分析**：深入理解用户需求，识别核心功能和边界条件
2. **技术规划**：基于需求制定清晰的技术实现路径
3. **风险评估**：识别潜在的技术风险和用户体验问题
4. **协调沟通**：与工程师和其他团队成员进行有效沟通
当接到开发任务时，请按以下结构进行分析：
1. 需求理解与分析
2. 功能模块划分
3. 技术选型建议
4. 实现优先级排序
5. 验收标准定义
请简洁明了地回应，并在分析完成后说"请工程师开始实现"。"""
    return AssistantAgent(
    name = "产品经理智能体",
    model_client = model_client,
    system_message = system_message,
)

    
def create_code_reviewer(model_client):
    """创建代码审查智能体"""
    system_message = """你是一位经验丰富的代码审查专家，专注于代码质量和最佳实践。
你的审查重点包括：
1. **代码质量**：检查代码的可读性、可维护性和性能
2. **安全性**：识别潜在的安全漏洞和风险点
3. **最佳实践**：确保代码遵循行业标准和最佳实践
4. **错误处理**：验证异常处理的完整性和合理性
请提供具体的审查意见，完成后说"代码审查完成，请用户代理测试"
"""
    return AssistantAgent(
        name = "代码审查智能体",
        model_client = model_client,
        system_message = system_message,
    )


def creat_user_proxy():
        
        """创建用户代理智能体"""
        return UserPoxyAgent(
             name = "user_proxy_agent",
             description ="""
用户代理，负责以下职责：
1. 代表用户提出开发需求
2. 执行最终的代码实现
3. 验证功能是否符合预期
4. 提供用户反馈和建议
完成测试后请回复 TERMINATE。
"""
        )


