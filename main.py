"""Inheritance is a powerful OOP concept that allows you to create new classes based  on existing classes. Here we'll create a Player class hierarchy for Bangladeshi cricket and football players"""

#Parent Class/BaseClass/Main Class
class Player:
    def __init__(self,name,age,gameName):
        self.name = name
        self.age = age
        self.gameName = gameName

    def display_info(self):
        print(f"Player:{self.name}")
        print(f"Age:{self.age}")
        print(f"Game::{self.gameName}")

#Child Class/Derived Class/Sub Class
class CricketPlayer(Player):
    def __init__(self,name,age,batting_avg,bowling_avg):
        super().__init__(name,age,"Cricket")#Using super() to call
        self.batting_avg = batting_avg
        self.bowling_avg = bowling_avg

    def display_info(self): #Method overriding
        super().display_info() #Caling parent's method
        print(f"Batting Average:{self.batting_avg}")
        print(f"Bowling Average:{self.bowling_avg}")

class FootBallPlayer(Player):
    def __init__(self,name,age,position,goals):
        super().__init__(name,age,"Football")#using super() again
        self.position = position
        self.goals = goals
    
    def display_info(self):
         super().display_info()
         print(f"Position:{self.position}")
         print(f"Career Goals:{self.goals}")

shakib = CricketPlayer("Shakib Al Hasan", 36,38.42,31.72)

jamal = FootBallPlayer("Jamal Bhuyan",33,"Midfielder",15)

print("--- Bangladeshi Cricket Player ---")
shakib.display_info()
print("--- Bangladeshi Football Player ---")
jamal.display_info()

print("\n --- Inhertiance Checks")
print(f"Is CricketPlayer a subclass of Player? {issubclass(CricketPlayer, Player)}")
print(f"Is FootballPlayer a subclass of Player? {issubclass(FootBallPlayer, Player)}")

print(f"Is FootballPlayer a subclass of CricketPlayer? {issubclass(FootBallPlayer, CricketPlayer)}")



        
