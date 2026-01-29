import asyncio
from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour


class DisasterEnvironment:
    """Simulated Ghana-focused disaster environment."""

    def __init__(self):
        self.disaster_types = [
            "Flooding",
            "Fire Outbreak",
            "Building Collapse",
            "Cholera Outbreak",
            "Gas Explosion",
            "Severe Storm"
        ]

        self.locations = [
            "Accra Central",
            "Circle",
            "Kaneshie",
            "Madina",
            "Tema",
            "Teshie",
            "Nungua",
            "Dansoman",
            "Achimota",
            "Kasoa"
        ]

    def sense(self):
        import random
        import datetime

        return {
            "disaster_type": random.choice(self.disaster_types),
            "severity": random.randint(1, 5),
            "location": random.choice(self.locations),
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }


class SensorAgent(Agent):
    class MonitorBehaviour(PeriodicBehaviour):
        async def run(self):
            percept = self.agent.environment.sense()

            log_message = (
                f"[{percept['timestamp']}] "
                f"SensorAgent detected {percept['disaster_type']} at {percept['location']} "
                f"(Severity: {percept['severity']})"
            )

            print(log_message)

            with open("event_logs.txt", "a") as f:
                f.write(log_message + "\n")

    async def setup(self):
        print("🔍 SensorAgent started monitoring disaster conditions in Greater Accra...")
        self.environment = DisasterEnvironment()
        self.add_behaviour(self.MonitorBehaviour(period=5))


async def main():
    jid = "agentjabbar@xmpp.jp"
    password = "agent1234"

    agent = SensorAgent(jid, password)
    await agent.start()

    try:
        await asyncio.sleep(30)  
    finally:
        await agent.stop()
        print("SensorAgent stopped.")


if __name__ == "__main__":
    asyncio.run(main())
