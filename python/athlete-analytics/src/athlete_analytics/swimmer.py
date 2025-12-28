
from .athlete import Athlete

class Swimmer(Athlete):
    total_swimmers=0
    def __init__(self,name:str,age:int,stroke_style:str,country:str=None,salary:float=None,personal_best_time:float=None):
        super().__init__(name,age,country,salary)
        self.stroke_style=stroke_style
        self.personal_best_time=personal_best_time

        Swimmer.total_swimmers+=1

    def __str__(self):
        return f"Swimmer: {self.name}, Age: {self.age}, Country: {self.country}, Salary: {self.salary}, " \
               f"Stroke Style: {self.stroke_style}, Personal Best: {self.personal_best_time}"

    def printStats(self):
        print(f"Swimmer Stats → Name: {self.name}, Age: {self.age}, Country: {self.country}, Salary: {self.salary}, "
              f"Stroke: {self.stroke_style}, Personal Best Time: {self.personal_best_time}")

    @staticmethod
    def parse(text):
        parts=text.split(":",1)
        values=[x.strip() for x in parts[1].split(",")]
        name=values[0]
        age=int(values[1])
        stroke_style=values[2]
        country=(values[3]) if len(values)>3 and values[3] else None
        salary = float(values[4]) if len(values) > 4 and values[4] else None
        personal_best = float(values[5]) if len(values) > 5 and values[5] else None
        return Swimmer(name, age, stroke_style, country, salary, personal_best)

    def stringify(self) -> str:
        country = self.country or ""
        salary = str(self.salary) if self.salary is not None else ""
        pbt = str(self.personal_best_time) if self.personal_best_time is not None else ""
        return (
            "Swimmer:"
            f"{self.name},{self.age},{self.stroke_style},"
            f"{country},{salary},{pbt}"
        )


