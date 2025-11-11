from andromeda.core.workflow import WorkflowBuilder, task
from andromeda.core.agent import Agent
from andromeda.config import AgentConfig, ModelConfig
from agents.todo_agent import get_todo_agent
from agents.web_agent import get_web_agent
from agents.code_agent import get_code_agent

todo_agent = get_todo_agent()
web_agent = get_web_agent()
code_agent = get_code_agent()

router_model = Agent(
    AgentConfig(
        name="classifier",
        model=ModelConfig(
            name="qwen2.5:7b",
            provider="ollama",
            other_args={"num_ctx": 40960},
        ),
        prompt="You are a classifier that routes tasks to todo, web, or code agents.",
    )
)

@task
def classify_prompt(state):
    prompt = state.get("prompt", "")
    classification = router_model.complete(
        f"""
        You are a routing assistant.
        Classify this user request into exactly one of the categories:
        [todo, web, code]

        Prompt: "{prompt}"
        Respond with only one word: todo, web, or code.
        """
    )
    category = classification.strip().lower()
    state["category"] = category
    print(f"[Classifier] → {category}")
    return state


@task
def route_to_agent(state):
    prompt = state["prompt"]
    category = state["category"]

    if category == "todo":
        result = todo_agent.run(prompt)
    elif category == "web":
        result = web_agent.run(prompt)
    elif category == "code":
        result = code_agent.run(prompt)
    else:
        result = f"Unknown category: {category}"

    print(f"\n[Agent: {category}] → {result}")
    state["result"] = result
    return state


@task
def show_output(state):
    print(state.get("result", "No result"))
    return state

workflow = (
    WorkflowBuilder(name="multi_agent_router")
    .start("classify_prompt").run(classify_prompt)
    .then("route_to_agent").run(route_to_agent)
    .then("show_output").run(show_output)
)

prompt="Write a Python function to reverse a list"
initial_state = {"prompt": prompt}
result = workflow.execute(initial_state)
print("\nWorkflow completed successfully!")
