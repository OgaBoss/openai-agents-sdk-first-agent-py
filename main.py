from dotenv import load_dotenv
import asyncio
from agents import Agent, Runner
load_dotenv(override=True)

agent = Agent(
    name="First Agent",
    instructions="You answer history questions clearly and concisely",
    model="gpt-4o-mini"
)

async def main() -> None:
    """ """
    result = await Runner.run(agent, "What year did the first man land on the moon?")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
