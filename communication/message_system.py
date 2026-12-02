class MessageSystem:

    def __init__(self):
        self.directory = {}
        self.message_queues = {}

    def register_agent(self, agent):
        agent_id = agent.agent_id

        self.directory[agent_id] = agent
        self.message_queues[agent_id] = []

    def send_message(self, message):
        receiver = message["receiver"]

        if receiver not in self.message_queues:
            return False

        self.message_queues[receiver].append(message)
        return True

    def receive_messages(self, agent_id):
        messages = self.message_queues.get(agent_id, [])

        self.message_queues[agent_id] = []

        return messages
