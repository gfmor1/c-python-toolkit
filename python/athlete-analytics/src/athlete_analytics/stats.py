from __future__ import annotations

from collections import Counter
from typing import Dict, List, Sequence, Tuple

from .hockeyplayer import HockeyPlayer
from .ballplayer import BasketballPlayer, FootballPlayer
from .swimmer import Swimmer


def counts(athletes: Sequence[object]) -> Dict[str, int]:
    hockey = sum(isinstance(a, HockeyPlayer) for a in athletes)
    basketball = sum(isinstance(a, BasketballPlayer) for a in athletes)
    football = sum(isinstance(a, FootballPlayer) for a in athletes)
    swimmer = sum(isinstance(a, Swimmer) for a in athletes)
    return {
        "HockeyPlayer": hockey,
        "BasketballPlayer": basketball,
        "FootballPlayer": football,
        "BallPlayer": basketball + football,
        "Swimmer": swimmer,
        "Total": len(athletes),
    }


def endorsements(athletes: Sequence[object]) -> Dict[str, int]:
    brands = []
    for a in athletes:
        if isinstance(a, (BasketballPlayer, FootballPlayer)):
            brand = getattr(a, "endorsement", None)
            if brand:
                brands.append(str(brand).strip())
    return dict(Counter(brands))


def hockey_goals_sorted(athletes: Sequence[object]) -> List[Tuple[int, str]]:
    players = [a for a in athletes if isinstance(a, HockeyPlayer)]
    # goals_scored might be None in some lines
    players.sort(key=lambda x: (-(getattr(x, "goals_scored", 0) or 0), getattr(x, "name", "")))
    return [(getattr(p, "goals_scored", 0) or 0, getattr(p, "name", "")) for p in players]


def football_touchdowns_sorted(athletes: Sequence[object]) -> List[Tuple[int, str]]:
    players = [a for a in athletes if isinstance(a, FootballPlayer)]
    players = [p for p in players if getattr(p, "touchdowns", None) is not None]
    players.sort(key=lambda x: (-(getattr(x, "touchdowns", 0) or 0), getattr(x, "name", "")))
    return [(getattr(p, "touchdowns", 0) or 0, getattr(p, "name", "")) for p in players]


def avg_salary(items: Sequence[object]) -> float:
    vals = [getattr(a, "salary", None) for a in items]
    vals = [v for v in vals if v is not None]
    return (sum(vals) / len(vals)) if vals else 0.0
