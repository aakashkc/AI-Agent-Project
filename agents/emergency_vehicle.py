from agents.base_vehicle import BaseVehicle


class EmergencyVehicleAgent(BaseVehicle):

    def __init__(self, agent_id, road, position, speed, destination, route):
        super().__init__(
            agent_id=agent_id,
            vehicle_type="EMERGENCY",
            road=road,
            position=position,
            speed=speed,
            destination=destination,
        )

        self.route = route
        self.priority_requested = False
