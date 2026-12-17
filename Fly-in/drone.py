from .classes import Hub, Connection, FlyInException, ZoneOption, HubOption
import heapq
import math


class Drone:
    def __init__(self, identity: int, start_hub: Hub,
                 end_hub: Hub) -> None:
        self.name = f"D{identity}"
        self.start_hub = start_hub
        self.end_hub = end_hub

    def find_shortest_path(self, hubs: list[Hub]) -> list[tuple[int, str]]:
        for hub in hubs:
            hub.visited = False
            hub.distance = math.inf
        self.start_hub.distance = 0
        heap = [(self.start_hub, [])]
        posible_paths = []
        while len(heap):
            this_hub, path = heapq.heappop(heap)
            if this_hub.visited:
                continue
            this_hub.visited = True;
            for connection in [con for con in this_hub.connections if
                               not con.other_hub.visited]:
                if connection.other_hub.zone == ZoneOption.BLOCKED:
                    continue
                cost = 1
                if connection.other_hub.zone == ZoneOption.RESTRICTED:
                    cost += 1
                while (connection.isfull(this_hub.distance + cost) or
                       connection.other_hub.isfull(this_hub.distance + cost)):
                       cost += 1
                if connection.other_hub.distance > this_hub.distance + cost:
                    connection.other_hub.distance = this_hub.distance + cost
                if connection.other_hub.hub_type == HubOption.END_HUB:
                    new_path = path.copy()
                    new_path.append(connection.other_hub)
                    posible_paths.append((this_hub.distance + cost, new_path))
                if this_hub + cost <= self.end_hub.distance:
                    new_path = path.copy()
                    new_path.append(connection.other_hub)
                    heapq.heappush(heap, (connection.other_hub, new_path))
        if self.end_hub.distance == math.inf:
            raise FlyInException("Unable to reach the end hub")
        posible_paths = [paths[1] for paths in posible_paths 
                         if paths[0] == self.end_hub.distance]
        num_priority_in_paths = []
        for path in posible_paths:
            num_priority_in_paths.append(len([hub for hub in path 
                                              if hub.zone == ZoneOption.PRIORITY]))
        idx = num_priority_in_paths.index(max(num_priority_in_paths))
        path: list[Hub] = posible_paths[idx]
        taken_path = []
        turn = 0
        previous_hub = self.start_hub
        for hub in path:
            is_restricted = 1 if hub.zone == ZoneOption.RESTRICTED else 0
            while turn < hub.distance - is_restricted:
                try:
                    previous_hub.drone_allocation[turn] += 1
                except KeyError:
                    previous_hub.drone_allocation[turn] = 1
                turn += 1
            con: Connection = [con for con in previous_hub.connections 
                   if con.other_hub.name == hub.name][0]
            try:
                con.drone_allocation[turn] += 1
            except KeyError:
                con.drone_allocation[turn] = 1
            if is_restricted:
                turn += 1
                try:
                    con.drone_allocation[turn] += 1
                except KeyError:
                    con.drone_allocation[turn] = 1
            previous_hub = hub
            # The subject now specifies we need to print whenever a drone is on
            # a restricted connection. They have however not updated the
            # parsing to give connections names. Great!!
            if hub.zone == ZoneOption.RESTRICTED:
                taken_path.append((hub.distance - 1, 
                                   f"{self.name}-{hub.name}Connection"))
            taken_path.append((hub.distance,
                               f"{self.name}-" +
                               f"{hub.color.text_to_colored(hub.name)}"))
        return taken_path
