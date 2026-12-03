from communication.message_system import MessageSystem


class TestAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id


communication = MessageSystem()

ambulance = TestAgent("ambulance_1")
signal = TestAgent("signal_1")

communication.register_agent(ambulance)
communication.register_agent(signal)

# Ambulance sends passage notification
communication.send_message(
    {
        "sender": "ambulance_1",
        "receiver": "signal_1",
        "message_type": "PASSAGE_NOTIFICATION",
        "data": {"road": "north", "status": "PASSED"},
    }
)

# Signal receives notification
messages = communication.receive_messages("signal_1")

for message in messages:
    print("Received:", message["message_type"])
    print("Status:", message["data"]["status"])
