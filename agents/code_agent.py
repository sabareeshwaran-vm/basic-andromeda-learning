from andromeda.config import AgentConfig, ModelConfig

def get_code_agent():
    return AgentConfig(
        name="code_agent",
        model=ModelConfig(name="qwen2.5:14b", provider="ollama", other_args={"num_ctx": 40960}),
        prompt=(
            "You are a coding assistant. Help users write, debug, and explain code in Python, SQL, and other languages."
        ),
    
    )
