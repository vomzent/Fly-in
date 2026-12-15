from .classes import Hub, Connection, FlyInException, ZoneOption, HubOption
import heapq
import math


class Drone:
    def __init__(self, identity: int, start_hub: Hub,
                 end_hub: Hub) -> None:
        self.name = f"D{identity}"
        self.start_hub = start_hub
        self.end_hub = end_hub

    def find_shortest_path(self, hubs: list[Hub]) -> list[list[Hub]]:
        for hub in hubs:
            hub.visited = False
            hub.distance = math.inf
        self.start_hub.distance = 0
        heap = [(self.start_hub, [self.start_hub])]
        posible_paths = []
        while len(heap):
            current_hub, path = heapq.heappop(heap)
            if current_hub.visited:
                continue
            current_hub.visited = True;
            for connection in [con for con in current_hub.connections if
                               not con.other_hub.visited]:
                cost = 1
                if connection.other_hub.zone == ZoneOption.RESTRICTED:
                    cost += 1
                if connection.other_hub.distance > current_hub.distance + cost:
                    connection.other_hub.distance = current_hub.distance + cost
                if connection.other_hub.hub_type == HubOption.END_HUB:
                    new_path = path.copy()
                    new_path.append(connection.other_hub)
                    posible_paths.append((new_path, current_hub + cost))
                if current_hub + cost <= self.end_hub.distance:
                    new_path = path.copy()
                    new_path.append(connection.other_hub)
                    heapq.heappush(heap, (connection.other_hub, new_path))
        if self.end_hub.distance == math.inf:
            raise FlyInException("Unable to find the end hub")
        print([(hub.distance, hub.name) for hub in hubs])
        for path, distance in posible_paths:
            print([hub.name for hub in path])
            print(distance)
        return posible_paths
