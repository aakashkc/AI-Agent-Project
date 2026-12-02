class BaseAgent:

    def __init__(self, agent_id, agent_type):

        self.agent_id = agent_id
        self.agent_type = agent_type

        self.knowledge = {}

    def perceive(self, environment):
        # Receive the observatioin from  the environment

        raise NotImplementedError

    def decide(self):
        # choose an action using the agent's knowledge and rules

        raise NotImplementedError

    def act(self, environment):
        # Request the environment to perform the action

        raise NotImplementedError
