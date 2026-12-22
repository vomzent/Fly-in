from .classes import Hub, Connection, FlyInException, ZoneOption
import heapq
import math


class Drone:
    """Drone class containing a drone that can find the shortest path

    It takes a name, start_hub, end_hub and hubs list finds the shortest paths
    beween the start_hub and end_hub. Picks a path based on priority.
    Then occupies that path by telling each hub where it will be.

    Attributes:
        name: The name of the Drone.
        start_hub: The Hub where the drone starts
        end_hub: The Hub to which the drone will navigate
        taken_path: A list of hubs which the drone has taken as path
        taken_path_printable: A list in format (Turn: int, Drone-Hub: str)
        taken_path_pygame: A list with the path made for the visualizer
    """
    def __init__(self, identity: int, start_hub: Hub,
                 end_hub: Hub, hubs: list[Hub]) -> None:
        """Initializes the drone and runs the pathfinding

        Args:
            identity: The id number of the drone
            start_hub: The Hub where the drone will start
            end_hub: The Hub to which the drone will navigate
            hubs: A list containing every Hub
        Raises:
            FlyInException: When a path cannot be found between hubs
        """
        self.name = f"D{identity}"
        self.start_hub = start_hub
        self.end_hub = end_hub
        self._hubs = hubs
        self._taken_path: list[Hub] = []
        self._printable_path: list[tuple[int, str]] = []
        self._pygame_path: list[tuple[tuple[int, int],
                                      tuple[str, str],
                                      bool]] = []
        _ = self.taken_path
        _ = self.taken_path_printable
        _ = self.taken_path_pygame

    def _find_shortest_paths(self) -> list[list[Hub]]:
        """Finds the shortest paths between start and end hub

        Returns:
            List[List[Hub]]: A list of shortest paths between hubs
        Raises:
            FlyInException: If a path to the end_hub couldn't be found
        """
        hubs = self._hubs
        for hub in hubs:
            hub.visited = False
            hub.distance = math.inf
        self.start_hub.distance = 0
        heap: list[tuple[Hub, list[Hub]]] = [(self.start_hub, [])]
        posible_paths = []
        while len(heap):
            this_hub, path = heapq.heappop(heap)
            if this_hub.name == self.end_hub.name:
                break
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
                if connection.other_hub.distance >= this_hub.distance + cost:
                    connection.other_hub.distance = this_hub.distance + cost
                else:
                    print("FAACK")
                    continue
                if this_hub + cost <= self.end_hub.distance:
                    new_path = path.copy()
                    new_path.append(connection.other_hub)
                    if connection.other_hub.name == self.end_hub.name:
                        print("HERE")
                        posible_paths.append((this_hub.distance + cost,
                                              new_path))
                    heapq.heappush(heap, (connection.other_hub, new_path))
        if self.end_hub.distance == math.inf:
            raise FlyInException("Unable to reach the end hub")
        print(posible_paths)
        ret = [paths[1] for paths in posible_paths
               if paths[0] == self.end_hub.distance]
        return ret

    @staticmethod
    def _pick_priority_path(paths: list[list[Hub]]) -> list[Hub]:
        """Picks the path with highest priority from paths list

        Args:
            paths: A list containing the paths to choose from
        Returns:
            list[Hub]: The path with the most priority Hubs
        """
        priority_list = []
        for path in paths:
            priority_list.append(len([hub for hub in path
                                      if hub.zone == ZoneOption.PRIORITY]))
        idx = priority_list.index(max(priority_list))
        return paths[idx]

    def _occupy_path(self, path: list[Hub]) -> None:
        """Occupies the path by telling the zones and connections where it is

        Args:
            path: A list of hubs representing the taken path
        """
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
            # if is_restricted:
            #     turn += 1
            #     try:
            #         con.drone_allocation[turn] += 1
            #     except KeyError:
            #         con.drone_allocation[turn] = 1
            previous_hub = hub

    @property
    def taken_path(self) -> list[Hub]:
        """Returns as a property the taken path

        Returns:
            list[Hub]: The path taken by the drone represented by Hubs
        """
        if not len(self._taken_path):
            shortest_paths = self._find_shortest_paths()
            print(shortest_paths)
            final_path = self._pick_priority_path(shortest_paths)
            self._occupy_path(final_path)
            self._taken_path = final_path
        return self._taken_path

    @property
    def taken_path_printable(self) -> list[tuple[int, str]]:
        """Returns as a property the taken path in a printfriendly format

        Returns:
            list[tuple[int, str]]: A list in format (turn, Drone-Hub)
        """
        if not len(self._printable_path):
            path = self.taken_path
            printable = []
            for hub in path:
                if hub.zone == ZoneOption.RESTRICTED:
                    printable.append((int(hub.distance - 1),
                                      f"{self.name}-{hub.name}Connection"))
                printable.append((int(hub.distance), f"{self.name}-"
                                  f"{hub.color.text_to_colored(hub.name)}"))
            self._printable_path = printable
        return self._printable_path

    @property
    def taken_path_pygame(self) -> list[tuple[tuple[int, int],
                                              tuple[str, str], bool]]:
        """Returns the taken path in a visualizer parsable format

        This property is designed to be used by the visualizer and specfies
        where the drone is at any moment. The elements inside shoul be read as
        followed:
            index 0: Specifies how long it took (from turn, until turn)
            index 1: Specifies which hubs (from hub, to hub)
            index 2: A boolean on if the hub is RESTRICTED

        Returns:
            list[tuple[tuple[int, int], tuple[str, str], bool]]: The list
        """
        if not len(self._pygame_path):
            pygame = []
            path = self.taken_path
            previous_hub = self.start_hub
            for hub in path:
                turns = (int(previous_hub.distance), int(hub.distance))
                names = (previous_hub.name, hub.name)
                b = True if hub.zone == ZoneOption.RESTRICTED else False
                pygame.append((turns, names, b))
                previous_hub = hub
            self._pygame_path = pygame
        return self._pygame_path
