# Tetris        DYOA Assignment 2 WS 2024
# Name:         Stefan Jović
# Student ID:   12233317

import pygame, sys, time, random
from pygame.locals import *
from framework import BaseGame


class Block:
    def __init__(self, game, block_name):
        self.name = block_name 
        self.color = game.block_colors[block_name]
        self.rotation = random.randrange(len(game.block_list[block_name]))
        self.set_shape(game.block_list[self.name][self.rotation])
        self.x = int(game.board_width / 2) - int(self.width / 2)
        self.y = 0


    def set_shape(self, shape):
        self.shape = shape 
        self.width = len(shape[0])
        self.height = len(shape)

  
    def right_rotation(self, rotation_options):
        self.rotation = (self.rotation + 1) % len(rotation_options)
        self.set_shape(rotation_options[self.rotation])


    def left_rotation(self, rotation_options):
        self.rotation = (self.rotation - 1) % len(rotation_options)
        self.set_shape(rotation_options[self.rotation])


class Game(BaseGame):
    def run_game(self): # run_game Methode # 
        self.gameboard = self.get_empty_board()

        current_block = self.get_new_block()
        next_block = self.get_new_block()

        self.score_dictionary = {0: 0, 1: 40, 2: 100, 3: 300, 4: 1200}

        pygame.mixer.init()
        pygame.mixer.music.load('tetris_song.mp3') # hier initialsieren wir den pygame-Sound, laden und
        pygame.mixer.music.play(-1) # spielen die Musik in einer Schleife 

        while True: # wir überprüfen hier, ob der Benutzer das Spiel beendet hat #
            self.test_quit_game()

            if current_block == None: # Wenn kein aktueller Block existiert ist,
                current_block = next_block # dann verwenden wir den nächsten Block aus next_block,
                next_block = self.get_new_block() # und generieren wir einen neuen Block für den nächsten Schritt

            if not self.is_block_on_valid_position(current_block): # wenn der Block nicht auf dem Spielfeld platziert werden kann, dann endet sich das Spiel #
                self.show_game_over_screen()
                return

            for event in pygame.event.get(): 
                if event.type == KEYDOWN:
                    if event.key == K_LEFT or event.key == K_a:
                        if self.is_block_on_valid_position(current_block, x_change=-1):
                            current_block.x -= 1
                    elif event.key == K_RIGHT or event.key == K_d:
                        if self.is_block_on_valid_position(current_block, x_change=1):
                            current_block.x += 1
                    elif event.key == K_DOWN or event.key == K_s:
                        if self.is_block_on_valid_position(current_block, y_change=1):
                            current_block.y += 1

                    elif event.key == K_q:
                        current_block.left_rotation(self.block_list[current_block.name])
                        if not self.is_block_on_valid_position(current_block):
                            current_block.right_rotation(self.block_list[current_block.name])
                            
                    elif event.key == K_e:
                        current_block.right_rotation(self.block_list[current_block.name])
                        if not self.is_block_on_valid_position(current_block):
                            current_block.left_rotation(self.block_list[current_block.name])

            if not self.is_block_on_valid_position(current_block, y_change=1):
                self.add_block_to_board(current_block)
                lines_removed = self.remove_complete_row()
                self.calculate_new_score(lines_removed, self.level)
                self.calculate_new_level(self.score)
                current_block = None
            else:
                current_block.y += 1

            self.display.fill(self.background) # dieser Teil wird verwendet, um alle Speilelemte zu zeichen #
            self.draw_game_board()
            self.draw_score()
            self.draw_level()
            self.draw_next_block(next_block)
            if current_block != None:
                self.draw_block(current_block)
            pygame.display.update()
            self.clock.tick(self.speed)

    def is_coordinate_on_board(self, x, y):
        return 0 <= x < self.board_width and 0 <= y < self.board_height


    def is_block_on_valid_position(self, block, x_change=0, y_change=0):
        for y, row in enumerate(block.shape):
            for x, cell in enumerate(row):
                if cell != '.':
                    new_x = block.x + x + x_change
                    new_y = block.y + y + y_change
                    if not self.is_coordinate_on_board(new_x, new_y) or self.gameboard[new_y][new_x] != '.':
                        return False
        return True


    def add_block_to_board(self, block):
        for y, row in enumerate(block.shape):
            for x, cell in enumerate(row): # dann geht durch alle Zellen in der Form des Blocks und 
                if cell != '.':
                    self.gameboard[block.y + y][block.x + x] = block.color


    def check_row_complete(self, y_coord):
        for x in range(self.board_width):
            if self.gameboard[y_coord][x] == '.':
                return False
        return True


    def remove_complete_row(self):
        lines_removed = 0
        y = self.board_height - 1
        while y >= 0:
            if self.check_row_complete(y):
                del self.gameboard[y]
                self.gameboard.insert(0, ['.'] * self.board_width)
                lines_removed += 1
                
            else:
                y -= 1
        return lines_removed


    def calculate_new_score(self, lines_removed, level):
        self.score += self.score_dictionary[lines_removed] * (level + 1)


    def set_game_speed(self, speed):
        self.speed = speed


    def calculate_new_level(self, score):
        new_level = score // 300
        if new_level > self.level:
            self.level = new_level
            self.set_game_speed(self.speed + 1)


    def get_new_block(self):
        blockname = random.choice(list(self.block_list.keys()))
        return Block(self, blockname)


    def draw_game_board(self):
        super().draw_game_board()
        self.draw_grid()


    def draw_grid(self):
        for x in range(self.board_width):
            for y in range(self.board_height):
                rect = pygame.Rect(
                    self.margin + x * self.box_size,
                    self.top_margin + y * self.box_size,
                    self.box_size,
                    self.box_size
                )
                pygame.draw.rect(self.display, self.colors['gray'], rect, 1)


    def show_game_over_screen(self):
        self.display.fill(self.background)
        font = pygame.font.Font(None, 48)
        game_over_text = font.render("Game Over", True, self.colors['red'])
        retry_text = font.render("Try Again", True, self.colors['white'])

        game_over_rect = game_over_text.get_rect(center=(self.window_width // 2, self.window_height // 3))
        retry_rect = retry_text.get_rect(center=(self.window_width // 2, self.window_height // 2))

        self.display.blit(game_over_text, game_over_rect)
        self.display.blit(retry_text, retry_rect)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == MOUSEBUTTONDOWN:
                    if retry_rect.collidepoint(event.pos):
                        waiting = False
                        self.run_game()


#-------------------------------------------------------------------------------------
# Do not modify the code below, your implementation should be done above
#-------------------------------------------------------------------------------------
def main():
    pygame.init()
    game = Game()

    game.display = pygame.display.set_mode((game.window_width, game.window_height))
    game.clock = pygame.time.Clock()
    pygame.display.set_caption('Tetris')

    game.run_game()
    game.show_text('Game Over')

if __name__ == '__main__':
    main()
