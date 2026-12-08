#include "snake.hpp"

#include <cassert>
#include <iostream>

using namespace snake;

int main() {
    // Moving into the current tail is safe when that tail vacates this tick.
    Game vacates(4, 4, {{1, 1}, {1, 2}, {0, 2}, {0, 1}}, Direction::left);
    assert(vacates.step() == MoveResult::moved);
    assert(vacates.alive);
    assert((vacates.body == std::vector<Cell>{{0, 1}, {1, 1}, {1, 2}, {0, 2}}));

    // The same destination is occupied if food causes growth; crash without mutation.
    Game growth_blocks(4, 4, {{1, 1}, {1, 2}, {0, 2}, {0, 1}}, Direction::left, {{0, 1}});
    const auto before = growth_blocks.body;
    assert(growth_blocks.step() == MoveResult::crashed);
    assert(!growth_blocks.alive);
    assert(growth_blocks.body == before);
    assert(growth_blocks.foods.size() == 1);

    // Food elsewhere grows the snake, consumes exactly one listed food, then wraps.
    Game food_and_wrap(3, 3, {{2, 1}}, Direction::right, {{0, 1}, {1, 1}});
    assert(food_and_wrap.step() == MoveResult::ate);
    assert((food_and_wrap.body == std::vector<Cell>{{0, 1}, {2, 1}}));
    assert((food_and_wrap.foods == std::vector<Cell>{{1, 1}}));
    assert(food_and_wrap.step() == MoveResult::ate);
    assert((food_and_wrap.body == std::vector<Cell>{{1, 1}, {0, 1}, {2, 1}}));
    assert(food_and_wrap.foods.empty());

    // A direct reverse request is ignored; the current direction continues.
    Game turn(5, 5, {{2, 2}, {1, 2}}, Direction::right);
    assert(turn.step(Direction::left) == MoveResult::moved);
    assert(turn.direction == Direction::right);
    assert((turn.body.front() == Cell{3, 2}));

    // A non-tail self-hit is fatal and leaves the body unchanged.
    Game self_hit(4, 4, {{1, 1}, {1, 2}, {2, 2}, {2, 1}}, Direction::down);
    const auto self_before = self_hit.body;
    assert(self_hit.step() == MoveResult::crashed);
    assert(self_hit.body == self_before);
    assert(self_hit.step() == MoveResult::crashed); // dead games remain stopped

    std::cout << "all snake movement tests passed\n";
}
