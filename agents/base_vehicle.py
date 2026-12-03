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

        if not self.knowledge:
            self.current_action = None
            return

        # Exit if the vehicle has reached the end of its road
        if self.knowledge["at_exit"]:
            self.current_action = {
                "type": "EXIT",
                "vehicle_id": self.agent_id,
                "road": self.road,
            }
            return

        # Otherwise, obey the traffic signal
        if not self.knowledge["signal_allows_movement"]:
            self.current_action = {"type": "WAIT", "vehicle_id": self.agent_id}
            return

        if self.knowledge["at_exit"]:
            self.current_action = {
                "type": "EXIT",
                "vehicle_id": self.agent_id,
                "road": self.road,
            }
            return

        if self.knowledge["next_cell_empty"]:
            self.current_action = {
                "type": "MOVE",
                "vehicle_id": self.agent_id,
                "road": self.road,
                "new_position": self.position + 1,
            }
        else:
            self.current_action = {"type": "WAIT", "vehicle_id": self.agent_id}

    def act(self, environment):
        # Request the environment to perform the action

        if self.current_action is not None:
            environment.apply_action(self.current_action)

    # The vehicle sends its action request to the environment.

    # The environment checks whether the requested movement is valid before changing the road state.

    # This separation is important: agents make decisions, while the environment controls the physical world.
