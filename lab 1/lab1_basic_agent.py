import asyncio
from spade.agent import Agent
from spade.behaviour import OneShotBehaviour


class MyFirstAgent(Agent):
    class HelloBehaviour(OneShotBehaviour):
        async def run(self):
            print("Hello World. \nI'm am your new agent call me Jabbar!")
            await self.agent.stop()

    async def setup(self):
        print("Setting up Lab1...")
        self.add_behaviour(self.HelloBehaviour())


async def main():
    jid = "agentjabbar@xmpp.jp"
    password = "agent1234"

    agent = MyFirstAgent(jid, password)
    await agent.start()

    while agent.is_alive():
        await asyncio.sleep(1)

    print("Agent stopped.")


if __name__ == "__main__":
    asyncio.run(main())
