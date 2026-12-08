#pragma once

#include <algorithm>
#include <optional>
#include <stdexcept>
#include <vector>

namespace snake {

struct Cell {
    int x{};
    int y{};
    friend bool operator==(Cell a, Cell b) { return a.x == b.x && a.y == b.y; }
    friend bool operator!=(Cell a, Cell b) { return !(a == b); }
};

enum class Direction { up, right, down, left };
enum class MoveResult { moved, ate, crashed };

inline bool opposite(Direction a, Direction b) {
    return (a == Direction::up && b == Direction::down) ||
           (a == Direction::down && b == Direction::up) ||
           (a == Direction::left && b == Direction::right) ||
           (a == Direction::right && b == Direction::left);
}

struct Game {
    int width;
    int height;
    // Body is ordered head first; foods are explicit to keep runs reproducible.
    std::vector<Cell> body;
    Direction direction;
    std::vector<Cell> foods;
    bool alive{true};

    Game(int w, int h, std::vector<Cell> initial_body, Direction initial_direction,
         std::vector<Cell> food_list = {})
        : width(w), height(h), body(std::move(initial_body)),
          direction(initial_direction), foods(std::move(food_list)) {
        if (width <= 0 || height <= 0 || body.empty())
            throw std::invalid_argument("board dimensions and body must be nonempty");
    }

    MoveResult step(std::optional<Direction> requested = std::nullopt) {
        if (!alive) return MoveResult::crashed;
        if (requested && !opposite(direction, *requested)) direction = *requested;

        Cell next = body.front();
        switch (direction) {
            case Direction::up:    --next.y; break;
            case Direction::right: ++next.x; break;
            case Direction::down:  ++next.y; break;
            case Direction::left:  --next.x; break;
        }
        next.x = (next.x + width) % width;
        next.y = (next.y + height) % height;

        const bool grows = std::find(foods.begin(), foods.end(), next) != foods.end();
        // On a non-growth move the tail leaves before collision is decided.
        const auto collision_end = grows ? body.end() : body.end() - 1;
        if (std::find(body.begin(), collision_end, next) != collision_end) {
            alive = false;
            return MoveResult::crashed;
        }

        body.insert(body.begin(), next);
        if (grows) {
            foods.erase(std::find(foods.begin(), foods.end(), next));
            return MoveResult::ate;
        }
        body.pop_back();
        return MoveResult::moved;
    }
};

} // namespace snake
