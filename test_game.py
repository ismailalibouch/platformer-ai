from game import Game

game = Game()

for i in range(600):
    game.step(2)

print(game.player.x, game.player.y, game.game_state)