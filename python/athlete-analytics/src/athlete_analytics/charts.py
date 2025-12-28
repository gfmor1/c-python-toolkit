from __future__ import annotations

from collections import Counter
from typing import Sequence

import matplotlib.pyplot as plt

from .ballplayer import BasketballPlayer, FootballPlayer
from .hockeyplayer import HockeyPlayer
from .swimmer import Swimmer
from .stats import avg_salary


def _plot_pie(labels, sizes, title: str, *, percent_fmt: str = "%1.1f%%") -> None:
    if not sizes or all((s == 0 for s in sizes)):
        print("No data available to chart.")
        return
    plt.pie(sizes, labels=labels, autopct=percent_fmt)
    plt.title(title)
    plt.show()


def chart_counts_level1(athletes: Sequence[object]) -> None:
    hp = [a for a in athletes if isinstance(a, HockeyPlayer)]
    bp = [a for a in athletes if isinstance(a, (BasketballPlayer, FootballPlayer))]
    sw = [a for a in athletes if isinstance(a, Swimmer)]
    _plot_pie(["HockeyPlayer", "BallPlayer", "Swimmer"], [len(hp), len(bp), len(sw)], "Number of Athletes (level 1)")


def chart_counts_leaf(athletes: Sequence[object]) -> None:
    hp = [a for a in athletes if isinstance(a, HockeyPlayer)]
    bkbp = [a for a in athletes if isinstance(a, BasketballPlayer)]
    fbp = [a for a in athletes if isinstance(a, FootballPlayer)]
    sw = [a for a in athletes if isinstance(a, Swimmer)]
    _plot_pie(["HockeyPlayer", "BasketballPlayer", "FootballPlayer", "Swimmer"],
              [len(hp), len(bkbp), len(fbp), len(sw)],
              "Number of Athletes (leaf level)")


def chart_salary_level1(athletes: Sequence[object]) -> None:
    hp = [a for a in athletes if isinstance(a, HockeyPlayer)]
    bp = [a for a in athletes if isinstance(a, (BasketballPlayer, FootballPlayer))]
    sw = [a for a in athletes if isinstance(a, Swimmer)]
    _plot_pie(["HockeyPlayer", "BallPlayer", "Swimmer"],
              [avg_salary(hp), avg_salary(bp), avg_salary(sw)],
              "Average Salary (level 1)")


def chart_salary_leaf(athletes: Sequence[object]) -> None:
    hp = [a for a in athletes if isinstance(a, HockeyPlayer)]
    bkbp = [a for a in athletes if isinstance(a, BasketballPlayer)]
    fbp = [a for a in athletes if isinstance(a, FootballPlayer)]
    sw = [a for a in athletes if isinstance(a, Swimmer)]
    _plot_pie(["HockeyPlayer", "BasketballPlayer", "FootballPlayer", "Swimmer"],
              [avg_salary(hp), avg_salary(bkbp), avg_salary(fbp), avg_salary(sw)],
              "Average Salary (leaf level)")


def chart_endorsements(athletes: Sequence[object]) -> None:
    brands = []
    for a in athletes:
        if isinstance(a, (BasketballPlayer, FootballPlayer)):
            brand = getattr(a, "endorsement", None)
            if brand:
                brands.append(str(brand).strip())
    ctr = Counter(brands)
    _plot_pie(list(ctr.keys()), list(ctr.values()), "Endorsements Distribution")
