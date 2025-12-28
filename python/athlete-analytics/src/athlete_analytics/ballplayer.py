from .athlete import Athlete

class BallPlayer(Athlete):
    def __init__(self,name:str,age:int,country:str=None,salary:float=None,team_name:str=None,jersey_number:int=None,endorsement:str=None):
        super().__init__(name,age,country,salary)
        self.team_name=team_name
        self.jersey_number=jersey_number
        self.endorsement=endorsement




class BasketballPlayer(BallPlayer):
    total_basketball_players=0

    def __init__(self,name:str,age:int,team_name:str,jersey_number:int,country:str=None,salary:float=None,endorsement:str=None,three_point_pct:float=None,rebounds:int=None):
        super().__init__(name,age,country,salary,team_name,jersey_number,endorsement)
        self.three_point_pct=three_point_pct
        self.rebounds=rebounds
        BasketballPlayer.total_basketball_players += 1




    def __str__(self):
        return f"BasketballPlayer: {self.name}, Age: {self.age}, Team: {self.team_name}, Jersey: {self.jersey_number}, " \
               f"Country: {self.country}, Salary: {self.salary}, Endorsement: {self.endorsement}, " \
               f"3P%: {self.three_point_pct}, Rebounds: {self.rebounds}"

    def printStats(self):
        print(
            f"Basketball Stats → Name: {self.name}, Age: {self.age}, Team: {self.team_name}, Jersey: {self.jersey_number}, "
            f"3P%: {self.three_point_pct}, Rebounds: {self.rebounds}")

    def printEndorsement(self):
        if self.endorsement:
            print(f"Endorsement: {self.endorsement}")

    @staticmethod
    def parse(text):
        parts = text.split(":", 1)
        values = [x.strip() for x in parts[1].split(",")]

        name = values[0]
        age = int(values[1])
        team = values[2]
        jersey = int(values[3])
        country = values[4] if len(values) > 4 and values[4] else None
        salary = float(values[5]) if len(values) > 5 and values[5] else None
        endorsement = values[6] if len(values) > 6 and values[6] else None
        pct = float(values[7]) if len(values) > 7 and values[7] else None
        rebounds = int(values[8]) if len(values) > 8 and values[8] else None

        return BasketballPlayer(name, age, team, jersey, country, salary, endorsement, pct, rebounds)

    def stringify(self) -> str:
        country = self.country or ""
        salary = str(self.salary) if self.salary is not None else ""
        endorsement = self.endorsement or ""
        pct = str(self.three_point_pct) if self.three_point_pct is not None else ""
        rebounds = str(self.rebounds) if self.rebounds is not None else ""
        return (
            "BasketballPlayer:"
            f"{self.name},{self.age},{self.team_name},{self.jersey_number},"
            f"{country},{salary},{endorsement},{pct},{rebounds}"
        )

class FootballPlayer(BallPlayer):
    total_football_players=0

    def __init__(self,name:str,age:int,team_name:str,jersey_number:int,country:str=None,salary:float=None,endorsement:str=None,touchdowns:int=None,passing_yards:int=None):
        super().__init__(name,age,country,salary,team_name,jersey_number,endorsement)
        self.touchdowns=touchdowns
        self.passing_yards=passing_yards

        FootballPlayer.total_football_players += 1





    def __str__(self):
        return f"FootballPlayer: {self.name}, Age: {self.age}, Team: {self.team_name}, Jersey: {self.jersey_number}, " \
               f"Country: {self.country}, Salary: {self.salary}, Endorsement: {self.endorsement}, " \
               f"Touchdowns: {self.touchdowns}, Passing Yards: {self.passing_yards}"

    def printStats(self):
        print(
            f"Football Stats → Name: {self.name}, Age: {self.age}, Team: {self.team_name}, Jersey: {self.jersey_number}, "
            f"Touchdowns: {self.touchdowns}, Passing Yards: {self.passing_yards}")

    @staticmethod
    def parse(text):
        parts = text.split(":", 1)
        values = [x.strip() for x in parts[1].split(",")]

        name = values[0]
        age = int(values[1])
        team = values[2]
        jersey = int(values[3])
        country = values[4] if len(values) > 4 and values[4] else None
        salary = float(values[5]) if len(values) > 5 and values[5] else None
        endorsement = values[6] if len(values) > 6 and values[6] else None
        touchdowns = int(values[7]) if len(values) > 7 and values[7] else None
        yards = int(values[8]) if len(values) > 8 and values[8] else None

        return FootballPlayer(name, age, team, jersey, country, salary, endorsement, touchdowns, yards)

    def stringify(self) -> str:
        country = self.country or ""
        salary = str(self.salary) if self.salary is not None else ""
        endorsement = self.endorsement or ""
        td = str(self.touchdowns) if self.touchdowns is not None else ""
        yards = str(self.passing_yards) if self.passing_yards is not None else ""
        return (
            "FootballPlayer:"
            f"{self.name},{self.age},{self.team_name},{self.jersey_number},"
            f"{country},{salary},{endorsement},{td},{yards}"
        )

    def printEndorsement(self):
        if self.endorsement:
            print(f"Endorsement: {self.endorsement}")



