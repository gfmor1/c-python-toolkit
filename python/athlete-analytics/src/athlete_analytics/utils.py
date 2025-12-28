from __future__ import annotations

import logging
from pathlib import Path
from typing import List

from .athlete import Athlete
from .ballplayer import BasketballPlayer, FootballPlayer
from .hockeyplayer import HockeyPlayer
from .swimmer import Swimmer

logger = logging.getLogger(__name__)


def load_athletes_from_file(filename: str) -> List[Athlete]:
    """Load athletes from a text file.

    Each line begins with a type prefix:
      - HockeyPlayer:
      - Swimmer:
      - BasketballPlayer:
      - FootballPlayer:

    Returns a *new* list. No globals.
    """
    athletes: List[Athlete] = []
    path = Path(filename)

    try:
        with path.open("r", encoding="utf-8") as file:
            for raw in file:
                line = raw.strip()
                if not line:
                    continue

                athlete: Athlete | None
                if line.startswith("HockeyPlayer:"):
                    athlete = HockeyPlayer.parse(line)
                elif line.startswith("Swimmer:"):
                    athlete = Swimmer.parse(line)
                elif line.startswith("BasketballPlayer:"):
                    athlete = BasketballPlayer.parse(line)
                elif line.startswith("FootballPlayer:"):
                    athlete = FootballPlayer.parse(line)
                else:
                    logger.warning("Unknown athlete type: %s", line.split(":", 1)[0])
                    continue

                if athlete is not None:
                    athletes.append(athlete)

        logger.info("Loaded %d athletes from %s", len(athletes), path)
        return athletes

    except FileNotFoundError:
        logger.warning("File not found: %s (starting with empty list)", path)
        return []

    except Exception as e:
        logger.exception("Error while reading %s: %s", path, e)
        return []


def save_athletes_to_file(athletes: List[Athlete], filename: str) -> None:
    """Save athletes to a text file."""
    path = Path(filename)

    try:
        with path.open("w", encoding="utf-8") as file:
            for a in athletes:
                # Each athlete class implements stringify()
                file.write(a.stringify() + "\n")
        logger.info("Saved %d athletes to %s", len(athletes), path)

    except Exception as e:
        logger.exception("Error saving %s: %s", path, e)
        raise
