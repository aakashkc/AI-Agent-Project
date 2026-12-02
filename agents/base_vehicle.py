from agents.base_agent import BaseAgent


class BaseVehicle(BaseAgent):

    def __init__(self, agent_id, vehicle_type, road, position, speed, destination):
        super().__init__(agent_id, vehicle_type)

        self.road = road
        self.position = position
        self.speed = speed
        self.destination = destination

        self.knowledge = {}
        self.current_action = None

    def perceive(self, environment):
        # Receive the observatioin from  the environment
        # The vehicle asks the environment for an observation.
        self.knowledge = environment.observe_vehicle(self.agent_id)
        # This is the vehicle's local knowledge, not the entire global environment.

        self.position = self.knowledge["position"]

    def decide(self):
        # choose an action using the agent's knowledge and rules
        # The vehicle decides what it wants to do.

        if not self.knowledge:
            self.current_action = None
            return

        # Rule 1: Do not move if the signal is red.
        if not self.knowledge["signal_allows_movement"]:
            self.current_action = {"type": "WAIT", "vehicle_id": self.agent_id}
            return

        # Rule 2: Do not move into an occupied cell.
        if not self.knowledge["next_cell_empty"]:
            self.current_action = {"type": "WAIT", "vehicle_id": self.agent_id}
            return

        # Rule 3: Otherwise, request movement.
        self.current_action = {
            "type": "MOVE",
            "vehicle_id": self.agent_id,
            "road": self.road,
            "new_position": self.position + 1,
        }

    def act(self, environment):
        # Request the environment to perform the action

        if self.current_action is not None:
            environment.apply_action(self.current_action)

    # The vehicle sends its action request to the environment.

    # The environment checks whether the requested movement is valid before changing the road state.

    # This separation is important: agents make decisions, while the environment controls the physical world.
