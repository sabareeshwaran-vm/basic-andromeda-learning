from andromeda.config import AgentConfig, ModelConfig
from andromeda.core.supervisor import Supervisor
from andromeda.core.workflow import HumanMessage
from agents.todo_agent import get_todo_agent
from agents.web_agent import get_web_agent
from agents.code_agent import get_code_agent

todo_agent = get_todo_agent()
web_agent = get_web_agent()
code_agent = get_code_agent()

supervisor_cfg = AgentConfig(
        name="supervisor",
        model=ModelConfig(name="gpt-oss:20b", provider="ollama")
    )
supervisor = Supervisor(
        agents=[todo_agent, web_agent, code_agent],
        config=supervisor_cfg
    )

prompt=input("enter input: ")
state = {
        "messages": [HumanMessage(content=prompt)],
        "plan": ["Select the right agent", "Generate the answer","Provide a brief answer"]
    }
resp = supervisor.supervise(state)
print("\nSupervisor Response:\n", resp)
msgs = supervisor.invoke([HumanMessage(content=prompt)])
print(msgs[-1].content)
