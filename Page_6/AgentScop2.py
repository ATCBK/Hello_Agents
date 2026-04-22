from agentscope.agent import AgentBase

class CustomAgent(AgentBase):
    def __init__(self, name ：str,**kwargs):
        super().__init__(name=name,**kwargs)

    def reply(self,X:Msg):->Msg:
        response=self.model(x.content)
        return Msg(name=self.name,content=response,role="assistant")
    
    def observe(self,X:Msg):
        self.memory.add(x)
        