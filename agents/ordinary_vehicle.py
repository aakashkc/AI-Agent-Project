from agents.base_vehicle import BaseVehicle


class OrdinaryVehicleAgent(BaseVehicle):

    def __init__(self, agent_id, vehicle_type, road, position, speed, destination):
        super().__init__(
            agent_id=agent_id,
            vehicle_type=vehicle_type,
            road=road,
            position=position,
            speed=speed,
            destination=destination,
        )

        self.emergency_warning_received = False
        self.is_yielding = False
