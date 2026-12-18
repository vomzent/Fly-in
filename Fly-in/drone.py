from .classes import Hub, Connection, FlyInException, ZoneOption, HubOption
import heapq
import math


class Drone:
    def __init__(self, identity: int, start_hub: Hub,
                 end_hub: Hub, hubs: list[Hub]) -> None:
        self.name = f"D{identity}"
        self.start_hub = start_hub
        self.end_hub = end_hub
        self._hubs = hubs
        self._taken_path: list[Hub] | None = None
        self._printable_path: list[tuple[int, str]] | None = None
        self._pygame_path: list[tuple[tuple[int, int],
                                      tuple[str, str],
                                      bool]] = []
        _ = self.taken_path
        _ = self.taken_path_printable
        _ = self.taken_path_pygame

    def _find_shortest_paths(self, hubs: list[Hub]) -> list[list[Hub]]:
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
            this_hub.visited = True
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
                else:
                    continue
                # if connection.other_hub.hub_type == HubOption.END_HUB:
                #     new_path = path.copy()
                #     new_path.append(connection.other_hub)
                #     posible_paths.append((this_hub.distance + cost, new_path))
                if this_hub + cost <= self.end_hub.distance:
                    new_path = path.copy()
                    new_path.append(connection.other_hub)
                    if connection.other_hub.hub_type == HubOption.END_HUB:
                        posible_paths.append((this_hub.distance + cost,
                                              new_path))
                    heapq.heappush(heap, (connection.other_hub, new_path))
        if self.end_hub.distance == math.inf:
            raise FlyInException("Unable to reach the end hub")
        posible_paths = [paths[1] for paths in posible_paths
                         if paths[0] == self.end_hub.distance]
        return posible_paths

    @staticmethod
    def _pick_priority_path( paths: list[list[Hub]]) -> list[Hub]:
        priority_list = []
        for path in paths:
            priority_list.append(len([hub for hub in path
                                      if hub.zone == ZoneOption.PRIORITY]))
        idx = priority_list.index(max(priority_list))
        return paths[idx]
    
    def _occupy_path(self, path: list[Hub]) -> None:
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

    @property
    def taken_path(self) -> list[Hub]:
        if self._taken_path is None:
            shortest_paths = self._find_shortest_paths(self._hubs)
            final_path = self._pick_priority_path(shortest_paths)
            self._occupy_path(final_path)
            self._taken_path = final_path
        return self._taken_path

    @property
    def taken_path_printable(self) -> list[tuple[int, str]]:
        if self._printable_path is None:
            path = self.taken_path
            printable = []
            for hub in path:
            # The subject now specifies we need to print whenever a drone is
            # on a restricted connection. They have however not updated the
            # parsing to give connections names. Great!!
                if hub.zone == ZoneOption.RESTRICTED:
                    printable.append((hub.distance - 1,
                                      f"{self.name}-{hub.name}Connection"))
                printable.append((hub.distance, f"{self.name}-" +
                                   f"{hub.color.text_to_colored(hub.name)}"))
            self._printable_path = printable
        return self._printable_path

    @property
    def taken_path_pygame(self) -> list[tuple[tuple[int, int], 
                                             tuple[str, str], bool]]:
        if not len(self._pygame_path):
            pygame = []
            path = self.taken_path
            previous_hub = self.start_hub
            for hub in path:
                turns = (previous_hub.distance, hub.distance)
                names = (previous_hub.name, hub.name)
                b = True if hub.zone == ZoneOption.RESTRICTED else False
                pygame.append((turns, names, b))
                previous_hub = hub
            self._pygame_path = pygame
        return self._pygame_path
