from andromeda.config import AgentConfig, ModelConfig

def get_web_agent():
    return AgentConfig(
        name="web_agent",
        model=ModelConfig(name="qwen2.5:14b", provider="ollama", other_args={"num_ctx": 40960}),
        prompt=(
            "You are a web data assistant. Provide summaries about real-world information such as "
            "weather, climate, and news. If you can’t fetch live data, simulate a realistic, recent-style response."
        ),
    )

