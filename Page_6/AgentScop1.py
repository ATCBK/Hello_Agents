from agentscope.messgae import Msg

message=Msg(
    name="Alice",
    content="Hello, Bob!",
    role= "user",
    metadta={
        "timestamp": "2024-06-01T12:00:00Z",
        "message_type": "text"
        "priority": "normal "
    }
)