from django.db import models

class Team(models.Model):
    """Represents the 64 tournament teams."""
    name = models.CharField(max_length=100, unique=True)
    seed = models.IntegerField(help_text="Crucial for the tiebreaker calculation")
    region = models.CharField(max_length=50)
    
    # Updated daily via your ESPN sync button
    current_win_prob = models.FloatField(default=0.0, help_text="Probability to win next game")
    is_active = models.BooleanField(default=True, help_text="False if eliminated from the real NCAA tournament")

    def __str__(self):
        return f"{self.name} ({self.seed})"

class Entry(models.Model):
    """Represents your 5 individual contest entries."""
    name = models.CharField(max_length=50) # e.g., "Entry 1", "Entry 2"
    is_alive = models.BooleanField(default=True)
    
    @property
    def tiebreaker_score(self):
        """Dynamically calculates the sum of seeds for all teams picked by this entry."""
        return sum(pick.team.seed for pick in self.picks.all())

    def __str__(self):
        return f"{self.name} - Score: {self.tiebreaker_score}"

class Pick(models.Model):
    """Tracks which team was used by which entry, and in what round."""
    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name='picks')
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    tournament_round = models.IntegerField() # e.g., 1 for Rd of 64, 2 for Rd of 32
    
    class Meta:
        # This is the magic constraint: It enforces at the database level 
        # that an entry can never select the same team twice.
        unique_together = ('entry', 'team') 

    def __str__(self):
        return f"{self.entry.name} -> {self.team.name} (Round {self.tournament_round})"