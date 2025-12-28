from .athlete import Athlete
from enum import Enum

class HockeyPosition(Enum):
    Forward="Forward"
    Defenseman="Defenseman"
    Goalie="Goalie"

class HockeyPlayer(Athlete):
    total_hockey_players=0

    def __init__(self,name:str,age:int,country:str=None,salary:float=None,position:HockeyPosition=None,goals_scored:int=None,stick_brand:str=None,skates_size:int=None):
        super().__init__(name,age,country,salary)
        self.position=HockeyPosition(position) if position else None
        self.goals_scored=goals_scored
        self.stick_brand=stick_brand
        self.skates_size=skates_size

        HockeyPlayer.total_hockey_players+=1


    def __str__(self):
        return f"HockeyPlayer: {self.name}, Age: {self.age}, Country: {self.country}, Salary: {self.salary}, " \
               f"Position: {self.position}, Goals: {self.goals_scored}, Stick: {self.stick_brand}, Skates: {self.skates_size}"


    def printStats(self):
        print(f"HockeyPlayer Stats → Name: {self.name}, Age: {self.age}, Country: {self.country}, Salary: {self.salary}, " 
              f"Goals Scored: {self.goals_scored}, Position: {self.position}, Stick Brand: {self.stick_brand}, Skates Size: {self.skates_size}")

    @staticmethod
    def parse(text):
        parts=text.split(":",1)
        values=[x.strip() for x in parts[1].split(",")]
        name=values[0]
        age=int(values[1])
        country=values[2] if len(values)>2 and values[2] else None
        salary=float(values[3]) if len(values)>3 and values[3] else None
        position=HockeyPosition(values[4]) if len(values)>4 and values[4] else None
        goals_scored = int(values[5]) if len(values) > 5 and values[5] else 0
        stick_brand = values[6] if len(values) > 6 and values[6] else None
        skates_size = int(values[7]) if len(values) > 7 and values[7] else None
        return HockeyPlayer(name, age, country, salary, position, goals_scored, stick_brand, skates_size)

    def stringify(self) -> str:
        country = self.country or ""
        salary = str(self.salary) if self.salary is not None else ""
        position = self.position.value if self.position is not None else ""
        goals = str(self.goals_scored) if self.goals_scored is not None else ""
        stick = self.stick_brand or ""
        skates = str(self.skates_size) if self.skates_size is not None else ""
        return (
            "HockeyPlayer:"
            f"{self.name},{self.age},{country},{salary},"
            f"{position},{goals},{stick},{skates}"
        )


