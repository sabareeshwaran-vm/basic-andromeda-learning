from andromeda.config import AgentConfig, ModelConfig

def get_todo_agent():
    return AgentConfig(
        name="todo_agent",
        model=ModelConfig(name="qwen2.5:14b", provider="ollama", other_args={"num_ctx": 40960}),
        prompt="You are a helpful assistant that manages to-do lists. Create, prioritize, and summarize tasks clearly."
    )
