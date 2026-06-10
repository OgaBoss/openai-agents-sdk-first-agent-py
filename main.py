from dotenv import load_dotenv
import asyncio
from agents import Agent, Runner, function_tool
from specialist import triage_agent
load_dotenv(override=True)

@function_tool
def history_fun_fact() -> str:
    return "Sharks are older than trees"

agent = Agent(
    name="First Agent",
    instructions="You answer history questions clearly and concisely",
    model="gpt-4o-mini",
    tools=[history_fun_fact]
)


async def main() -> None:
    result = await Runner.run(triage_agent, "127 divided by 17 to 2 decimal places ")
    print(result.final_output)
    print(result.last_agent.name)


if __name__ == "__main__":
    asyncio.run(main())
