# Snake in C++

COMPENG 2SH4 · December 2025 · two-person project

i worked on the player state and movement: turn input, board wraparound and self-collision. i also wrote the copy constructor, assignment operator and destructor for the heap-backed coordinate class. that mattered once the game started copying coordinates into the lists rather than just passing them around.

the biggest integration snag was food. i changed the game from one food item to a list and made spawning check the snake's body. the renderer still expected one item, so we had to change the drawing loop together. my partner led the initial game loop, array-list container and renderer.

the submitted project builds with its POSIX makefile and ncurses. it was smoke-tested in a terminal for startup and board rendering; that check didn't exercise a full game. the course source and UI scaffold aren't included here. the [later data-structures labs](../2026-07-cpp-data-structures/) picked up a related question: how does the cost of moving the snake change with a different list implementation?

## run it

[headless movement tests](movement/): a new C++17 version of just the state transitions. try moving into the old tail cell. it's legal if the tail moves away, a collision if the snake grows.

skills: C++, copy semantics, input and game state, modular integration and terminal UI.
