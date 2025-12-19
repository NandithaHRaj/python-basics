class GameStats:
    """Track game statistics"""
    def __init__(self,ai_game):
        """Initialize Statistics"""
        self.settings = ai_game.settings
        self.reset_stats()

    def reset_stats(self):
        """Initialize Statistics that can change during the game."""
        self.ships_remaining = self.settings.ship_limit