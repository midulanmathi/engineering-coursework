# snake movement

headless c++17 movement state with explicit food positions for repeatable runs.

run: `c++ -std=c++17 -Wall -Wextra -pedantic test_snake.cpp -o test_snake && ./test_snake`

lesson: moving into the tail is legal only when it leaves this turn; eating prevents that vacancy, so the same cell is a collision.

challenge: add a seeded food spawner and test that it never places food on the snake.
