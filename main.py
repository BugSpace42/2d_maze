import random
import os

WALL = '#'
EMPTY = ' '
PLAYER = '@'
EXIT = 'X'

WIDTH = 21
HEIGHT = 15

class MazeGame:
    def __init__(self):
        self.maze = []
        self.player_pos = (1, 1)
        self.exit_pos = (HEIGHT - 2, WIDTH - 2)
        self.moves = 0
        self.generate_maze()
        self.place_player_and_exit()
    
    def generate_maze(self):
        self.maze = [[WALL for _ in range(WIDTH)] for _ in range(HEIGHT)]
        stack = [(1, 1)]
        self.maze[1][1] = EMPTY
        
        while stack:
            current = stack[-1]
            y, x = current
            neighbors = []
            if y - 2 > 0 and self.maze[y - 2][x] == WALL:
                neighbors.append((y - 2, x, y - 1, x))
            if y + 2 < HEIGHT - 1 and self.maze[y + 2][x] == WALL:
                neighbors.append((y + 2, x, y + 1, x))
            if x - 2 > 0 and self.maze[y][x - 2] == WALL:
                neighbors.append((y, x - 2, y, x - 1))
            if x + 2 < WIDTH - 1 and self.maze[y][x + 2] == WALL:
                neighbors.append((y, x + 2, y, x + 1))
            
            if neighbors:
                ny, nx, wy, wx = random.choice(neighbors)
                self.maze[ny][nx] = EMPTY
                self.maze[wy][wx] = EMPTY
                stack.append((ny, nx))
            else:
                stack.pop()
        
        for _ in range((WIDTH * HEIGHT) // 10):
            y = random.randint(1, HEIGHT - 2)
            x = random.randint(1, WIDTH - 2)
            if self.maze[y][x] == WALL:
                empty_count = 0
                for dy, dx in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < HEIGHT and 0 <= nx < WIDTH and self.maze[ny][nx] == EMPTY:
                        empty_count += 1
                if empty_count >= 2:
                    self.maze[y][x] = EMPTY
    
    def place_player_and_exit(self):
        self.player_pos = (1, 1)
        self.exit_pos = (HEIGHT - 2, WIDTH - 2)
        self.maze[HEIGHT - 2][WIDTH - 2] = EXIT
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display(self):
        print(f"Лабиринт")
        print(f"Ходов: {self.moves}")
        
        for i, row in enumerate(self.maze):
            line = ""
            for j, cell in enumerate(row):
                if (i, j) == self.player_pos:
                    line += PLAYER
                elif (i, j) == self.exit_pos:
                    line += EXIT
                else:
                    line += cell
                line += " "
            print(line)
        
        print("Достигните выхода (X)")
        print("Управление: W(вверх) A(влево) S(вниз) D(вправо)")
        print("Q - выход из игры")
    
    def move(self, dx, dy):
        y, x = self.player_pos
        new_y, new_x = y + dy, x + dx
        
        if 0 <= new_y < HEIGHT and 0 <= new_x < WIDTH:
            if self.maze[new_y][new_x] != WALL:
                self.player_pos = (new_y, new_x)
                self.moves += 1
                return True
        return False
    
    def check_win(self):
        return self.player_pos == self.exit_pos
    
    def get_input(self):
        key = input("\nВаш ход: ").upper()
        
        moves = {
            'W': (-1, 0),  # Вверх
            'S': (1, 0),   # Вниз
            'A': (0, -1),  # Влево
            'D': (0, 1)    # Вправо
        }
        
        return moves.get(key, (0, 0)), key == 'Q'
    
    def run(self):
        self.clear_screen()
        
        while True:
            self.display()
            if self.check_win():
                self.clear_screen()
                print(f"\nПоздравляю! Вы прошли лабиринт за {self.moves} ходов!")
                print("Игра завершена.")
                break
            
            (dy, dx), quit_game = self.get_input()
            
            if quit_game:
                print("\nДо свидания\n")
                break
            
            if dx == 0 and dy == 0:
                print("Используйте клавиши W, A, S, D или Q")
                continue
            
            if self.move(dx, dy):
                self.clear_screen()
            else:
                print("Стена! Попробуйте другой путь")
                input("Нажмите Enter для продолжения")
                self.clear_screen()


game = MazeGame()
game.run()
