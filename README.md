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
