from dotenv import load_dotenv
from andromeda.config import AndromedaConfig, SupervisorConfig
from andromeda.core.team import Team
from agents.todo_agent import get_todo_agent
from agents.web_agent import get_web_agent
from agents.code_agent import get_code_agent
from agents.supervisor import get_supervisor_agent

def main():
    print("\n=== Multi-Agent System (To-Do | Web | Code)  ===\n")
    load_dotenv()

    todo_agent = get_todo_agent()
    web_agent = get_web_agent()
    code_agent = get_code_agent()
    supervisor = get_supervisor_agent()

    config = AndromedaConfig(
        agents=[todo_agent, web_agent, code_agent],
        supervisor=SupervisorConfig(
            name="supervisor",
            model=supervisor.config.model
        )
    )

    team = Team(config)

    while True:
        query = input("\nEnter your request (or type 'exit' to quit): ").strip()
        if query.lower() == "exit":
            print("Exiting Multi-Agent System. Goodbye!")
            break

        response =team.begin(
    f"Answer briefly and clearly: {query}",
    token_limit=300 
)

        if hasattr(response, "content"):
            print(f"Assistant: {response.content}\n")
        elif isinstance(response, dict) and "content" in response:
            print(f"Assistant: {response['content']}\n")
        else:
            print(f"Assistant: {str(response)}\n")

if __name__ == "__main__":
    main()
