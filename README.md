_This project has been created as part of the 42 curriculum by vcoevert_

# Fly-in
Fly-In is a project written in python that simulates drones finding and navigating the fastest path in a network of hubs.<br>
It utilizes Dijkstra's algorithm for finding the shortest path and pygame to provide visuals.<br>
The goal of the project wasn't to teach anything new, but just to strenghten object oriented programming design and a fun dive into industry standard algorithms.

## Instructions
### Prerequisites
The program must be run using the `uv` package and project manager.<br>
It (alongside python) must be installed on your system.<br>
Instalation instructions for uv can be found [here](https://docs.astral.sh/uv/#installation)<br>
On specifically `NixOS` (and maybe other distros) `uv` will not be able to create the correct runtime environment due to how nix stores system libraries in weird paths.<br>

### Running the program
To run the program simply type:<br>
```uv run python3 -m FlyIn```
The FlyIn program will try to look for a `maps` folder. Then runs the first `.txt` file it finds.<br>
For an exaple map see [Usage Example](#Usage Example)
Optionally with the flag `--map` a filepath can be specified that the program will as configuration file<br>
There are also the flags `--visual` and `--non-visual` to turn the visualization on or off (on by default)<br>

### Makefile usage
A Makefile is provided to make usage and management of this program easier.<br>
It contains the following targets:
| target | description |
|--|--|
| install | Runs `uv sync` and install project dependencies |
| run | Runs the program using `uv run python3 -m FlyIn --map $(MAP)`<br>A custom map can be set using the `MAP` environment variable |
| debug | Runs the program through the `pdb` debugger |
| clean | Removes temporary files and caches |
| lint | Runs `flake8` and `mypy` to check linting and static typing |
| lint-strict | Runs `flake8` and `mypy` in stict mode |

## Sources
My peers!!!! Including but not limited to:
- ivan-der
- maavan-d

https://www.geeksforgeeks.org/python/python-list-slicing/
https://www.w3schools.com/python/python_lists_comprehension.asp
https://stackoverflow.com/questions/4842424/list-of-ansi-color-escape-sequences
https://www.geeksforgeeks.org/python/python-property-decorator-property/
https://www.slingacademy.com/article/how-to-use-enums-with-pydantic/
https://numpy.org/doc/stable/reference/generated/numpy.argmax.html
https://github.com/Ilaivdv/codam-fly-in/blob/main/src/render/render_term.py
https://www.pygame.org/docs/
https://www.pygame.org/docs/tut/PygameIntro.html
https://www.pygame.org/docs/tut/ChimpLineByLine.html
https://www.pygame.org/docs/ref/sprite.html
https://www.pygame.org/docs/ref/surface.html
https://www.pygame.org/docs/ref/display.html
https://www.pygame.org/docs/ref/image.html
https://www.pygame.org/docs/ref/rect.html
https://pyga.me/docs/tutorials/en/move-it.html
https://stackoverflow.com/questions/2214575/passing-arguments-to-make-run
https://www.geeksforgeeks.org/python/heap-queue-or-heapq-in-python/
https://www.geeksforgeeks.org/python/heapq-with-custom-predicate-in-python/
https://pyga.me/docs/ref/draw.html
https://en.wikipedia.org/wiki/ANSI_escape_code#Colors
https://stackoverflow.com/questions/27282660/setting-environment-variables-in-a-makefile
https://www.geeksforgeeks.org/python/python-find-index-of-maximum-item-in-list/
https://pyga.me/docs/ref/math.html
https://www.geeksforgeeks.org/python/how-to-round-numbers-in-python/
https://docs.python.org/3/library/os.html#os.walk
https://google.github.io/styleguide/pyguide.html

#### AI was not used in the making of this project.
All the code and documentation (README and docstrings) was lovingly handcrafted by me :)<br>

## Algorithm choices and implementation strategy
Before starting this project i had already made a pathfinder in the A-maze-ing project, where you build a maze generator and solver<br>
Going into this project i already knew about dijkstra's solving algorithm. And i was thinking about implementing either it or A*.<br>
The algorithm was decided after talking to my peers and realizing A* in this project would not have too big of a benefit.<br>
A* is nice when you need to mostly go in a straight path but avoid obstacles.<br>
In Fly-in however speed is based on how many hubs you pass and not about traveling the least distance.<br>
Due to that dijkstra was chosen.<br>
Comming from a hobbiest game development background i had no trouble imagining which responsiblities would be handed to which objects.<br>
I early on decided that each Hub would keep track of it's own connections and capacity, 
Each Drone would get a list containing the map and would communicate to the hubs when it would be where.<br>
This innitial design kept sticking throughout the entire project.<br>

## Visual implementation features
The visual implementation is twofold.<br>
Not only is there colored terminal output conforming to the subject's format, from which zone states can be infered by looking at the drone's movements.<br>
Significant time and effort was also spent creating a graphical visualization using pygame.<br>
The graphical implementation creates a window on which all zones are displayed, scaled to fit the screen.<br>
This helps the user clearly reason why paths were chosen. Not having to keep track themselves where drones are in any given scenario.<br>

## Usage exaple
Given the map file `example.txt`:<br>
```text
nb_drones: 8

start_hub: hub 0 0 [color=green]
hub: unrestricted1 1 0 []
hub: restricted2 1 -1 [max_drones=2 zone=restricted color=orange]
hub: restricted3 2 0 [max_drones=8 zone=restricted color=orange]
end_hub: end 3 0 [color=red]
connection: hub-unrestricted1 
connection: hub-restricted2
connection: unrestricted1-restricted3
connection: restricted2-restricted3
connection: restricted3-end
onnection: restricted3-end
```
This map can be run using `uv run python -m FlyIn --map example.txt`<br>
The program will first parse this configuration and create a Configuration object with these parameters<br>
Then the FlyIn class will take that Configuration object.
Instatiate the correct number of drones and run the simulation.<br>
Output to the terminal for the example map would look like this:
```shell
pygame-ce 2.5.8 (SDL 2.32.10, Python 3.13.1)
D1-[38;2;255;255;255munrestricted1[0m D3-restricted2Connection
D1-restricted3Connection D2-[38;2;255;255;255munrestricted1[0m D3-[38;2;255;127;0mrestricted2[0m
D1-[38;2;255;127;0mrestricted3[0m D2-restricted3Connection D3-restricted3Connection D4-[38;2;255;255;255munrestricted1[0m D5-restricted2Connection
D1-[38;2;255;0;0mend[0m D2-[38;2;255;127;0mrestricted3[0m D3-[38;2;255;127;0mrestricted3[0m D5-[38;2;255;127;0mrestricted2[0m
D2-[38;2;255;0;0mend[0m D4-restricted3Connection D5-restricted3Connection D6-[38;2;255;255;255munrestricted1[0m D7-restricted2Connection
D3-[38;2;255;0;0mend[0m D4-[38;2;255;127;0mrestricted3[0m D5-[38;2;255;127;0mrestricted3[0m D7-[38;2;255;127;0mrestricted2[0m
D4-[38;2;255;0;0mend[0m D6-restricted3Connection D7-restricted3Connection D8-[38;2;255;255;255munrestricted1[0m
D5-[38;2;255;0;0mend[0m D6-[38;2;255;127;0mrestricted3[0m D7-[38;2;255;127;0mrestricted3[0m
D6-[38;2;255;0;0mend[0m D8-restricted3Connection
D7-[38;2;255;0;0mend[0m D8-[38;2;255;127;0mrestricted3[0m
D8-[38;2;255;0;0mend[0m
```
