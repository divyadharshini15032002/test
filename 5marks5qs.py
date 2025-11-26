import random
class NumberGame:
    def __init__(self):
        self.target_number = 0
        self.attempts = 0
        def start_game(self, min_num=1, max_num=100):
            self.min_num=min_num
            self.max_num=max_num
            pass
        def guess(self, number):
            pass
        def get_attempts(self):
            pass
        game = NumberGame()
        game.start_game(1, 50)
        print(game.guess(25))
        print(game.guess(40))
        print(f"Attempts: {game.get_attempts()}")
