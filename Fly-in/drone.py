from .classes import Hub, Connection, FlyInException, ZoneOption
import heapq
import math


class Drone:
    def __init__(self, identity: int, start_hub: Hub,
                 end_hub: Hub) -> None:
        self.name = f"D{identity}"
        self.start_hub = start_hub
        self.end_hub = end_hub

    def find_shortest_path(self, hubs: list[Hub]) -> list[Hub]:
        for hub in hubs:
            hub.visited = False
            hub.distance = math.inf
        self.start_hub.distance = 0
        heap = [(self.start_hub, [self.start_hub])]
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
                if current_hub.distance + cost < self.end_hub.distance:
                    heapq.heappush(heap, (distance + cost, connection.other_hub))
        if self.end_hub.distance == math.inf:
            raise FlyInException("Unable to find the end hub")
        path = [self.end_hub]
        print([hub.distance for hub in hubs])
        while True:
            raise FlyInException(":(")
