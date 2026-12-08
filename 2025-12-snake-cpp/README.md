# Snake in C++

COMPENG 2SH4 · December 2025 · two-person project

I worked on the player state and movement: turn input, board wraparound and self-collision. I also wrote the copy constructor, assignment operator and destructor for the heap-backed coordinate class. That mattered once the game started copying coordinates into the lists rather than just passing them around.

The biggest integration snag was food. I changed the game from one food item to a list and made spawning check the snake's body. The renderer still expected one item, so we had to change the drawing loop together. My partner led the initial game loop, array-list container and renderer.

The submitted project builds with its POSIX makefile and ncurses. It was smoke-tested in a terminal for startup and board rendering; that check didn't exercise a full game. The course source and UI scaffold aren't included here. The [later data-structures labs](../2026-07-cpp-data-structures/) picked up a related question: how does the cost of moving the snake change with a different list implementation?

Skills: C++, copy semantics, input and game state, modular integration and terminal UI.
