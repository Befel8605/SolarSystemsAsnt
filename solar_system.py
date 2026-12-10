"""Console-based Solar System explorer with built-in Solar System data."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Dict, List, Optional, Type, TypeVar


# Planet masses, average distances from the Sun and selected moon lists are
# based on Wikipedia contributors (n.d.), 'Solar System':
# https://en.wikipedia.org/wiki/Solar_System
# Stack Overflow contributors (n.d.) informed the query matching and testing
# patterns: https://stackoverflow.com/questions/1846833/matching-stored-keywords-phrases-in-text
# https://stackoverflow.com/questions/60204007/unit-testing-assertions-in-command-line-applications-with-click

_BUILTIN_BODY_DATA = {
    "planets": [
        {
            "name": "Mercury",
            "mass_1e24_kg": 0.330103,
            "distance_million_km": 57.91,
            "moons": [],
        },
        {
            "name": "Venus",
            "mass_1e24_kg": 4.86731,
            "distance_million_km": 108.21,
            "moons": [],
        },
        {
            "name": "Earth",
            "mass_1e24_kg": 5.97217,
            "distance_million_km": 149.6,
            "moons": ["Moon"],
        },
        {
            "name": "Mars",
            "mass_1e24_kg": 0.641691,
            "distance_million_km": 227.94,
            "moons": ["Phobos", "Deimos"],
        },
        {
            "name": "Jupiter",
            "mass_1e24_kg": 1898.125,
            "distance_million_km": 778.57,
            "moons": ["Io", "Europa", "Ganymede", "Callisto"],
        },
        {
            "name": "Saturn",
            "mass_1e24_kg": 568.317,
            "distance_million_km": 1433.53,
            "moons": ["Titan", "Enceladus", "Rhea", "Mimas"],
        },
        {
            "name": "Uranus",
            "mass_1e24_kg": 86.8099,
            "distance_million_km": 2872.46,
            "moons": ["Miranda", "Ariel", "Umbriel", "Titania", "Oberon"],
        },
        {
            "name": "Neptune",
            "mass_1e24_kg": 102.4092,
            "distance_million_km": 4495.06,
            "moons": ["Triton", "Proteus", "Nereid"],
        },
    ],
    "dwarf_planets": [
        {
            "name": "Pluto",
            "mass_1e24_kg": 0.01303,
            "distance_million_km": 5906.44,
            "moons": ["Charon", "Nix", "Hydra"],
        },
    ],
}


class SolarSystemError(Exception):
    """Base exception for Solar System explorer errors."""


class DataValidationError(SolarSystemError):
    """Raised when Solar System data is missing or invalid."""


class InvalidQueryError(SolarSystemError):
    """Raised when a user question is empty or cannot be understood."""


class CelestialBody:
    """Shared attributes and formatting for planets and dwarf planets."""

    classification = "Celestial body"

    def __init__(
        self,
        name: str,
        mass_1e24_kg: float,
        distance_million_km: float,
        moons: List[str],
    ) -> None:
        if not isinstance(name, str) or not name.strip():
            raise DataValidationError("Body name must be a non-empty string.")
        if (
            not isinstance(mass_1e24_kg, (int, float))
            or isinstance(mass_1e24_kg, bool)
            or not math.isfinite(mass_1e24_kg)
            or mass_1e24_kg <= 0
        ):
            raise DataValidationError(f"Invalid mass for {name}: {mass_1e24_kg}")
        if (
            not isinstance(distance_million_km, (int, float))
            or isinstance(distance_million_km, bool)
            or not math.isfinite(distance_million_km)
            or distance_million_km <= 0
        ):
            raise DataValidationError(f"Invalid distance for {name}: {distance_million_km}")
        if not isinstance(moons, list) or not all(
            isinstance(moon, str) and moon.strip() for moon in moons
        ):
            raise DataValidationError(f"Invalid moons list for {name}.")

        self.name = name.strip()
        self.mass_1e24_kg = float(mass_1e24_kg)
        self.distance_million_km = float(distance_million_km)
        self.moons = [moon.strip() for moon in moons]

    @property
    def moon_count(self) -> int:
        """Number of moons recorded in the sample dataset."""
        return len(self.moons)

    def format_moons(self) -> str:
        """Return the recorded moon names as readable text."""
        return ", ".join(self.moons) if self.moons else "None"

    def describe(self) -> str:
        """Return all stored details for this body."""
        return (
            f"{self.name}:\n"
            f"  Mass: {self.mass_1e24_kg:.7g} x 10^24 kg\n"
            f"  Distance from the Sun: {self.distance_million_km:.4f} million km\n"
            f"  Moons ({self.moon_count} listed): {self.format_moons()}"
        )


class Planet(CelestialBody):
    """One of the eight planets in the main planet list."""

    classification = "Planet"


class DwarfPlanet(CelestialBody):
    """A dwarf planet, stored separately from the eight planets."""

    classification = "Dwarf Planet"


BodyType = TypeVar("BodyType", bound=CelestialBody)


class SolarSystem:
    """Validates and provides access to planets and dwarf planets."""

    def __init__(
        self,
        planets: List[Planet],
        dwarf_planets: Optional[List[DwarfPlanet]] = None,
    ) -> None:
        self._planets = self._index_bodies(planets, "planet")
        self._dwarf_planets = self._index_bodies(dwarf_planets or [], "dwarf planet")
        overlap = self._planets.keys() & self._dwarf_planets.keys()
        if overlap:
            raise DataValidationError(
                f"A body cannot be both a planet and a dwarf planet: {', '.join(sorted(overlap))}."
            )

    @staticmethod
    def _index_bodies(bodies: List[BodyType], label: str) -> Dict[str, BodyType]:
        indexed: Dict[str, BodyType] = {}
        for body in bodies:
            key = body.name.casefold()
            if key in indexed:
                raise DataValidationError(f"Duplicate {label} name: {body.name}.")
            indexed[key] = body
        return indexed

    @classmethod
    def _load_bodies(cls, entries: object, body_type: Type[BodyType], label: str) -> List[BodyType]:
        if not isinstance(entries, list):
            raise DataValidationError(f"'{label}' must be a list.")

        bodies: List[BodyType] = []
        for entry in entries:
            if not isinstance(entry, dict):
                raise DataValidationError(f"Each {label[:-1]} entry must be a JSON object.")
            try:
                bodies.append(
                    body_type(
                        name=entry["name"],
                        mass_1e24_kg=entry["mass_1e24_kg"],
                        distance_million_km=entry["distance_million_km"],
                        moons=entry.get("moons", []),
                    )
                )
            except KeyError as exc:
                raise DataValidationError(
                    f"Missing required {label[:-1]} field: {exc.args[0]}"
                ) from exc
        return bodies

    @classmethod
    def from_json_file(cls, file_path: Path) -> SolarSystem:
        """Read and validate the JSON dataset at ``file_path``."""
        if not file_path.is_file():
            raise DataValidationError(f"Data file not found: {file_path}")

        try:
            payload = json.loads(file_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise DataValidationError(f"Failed to read JSON data: {exc}") from exc

        if not isinstance(payload, dict) or "planets" not in payload:
            raise DataValidationError("JSON root must be an object containing a 'planets' list.")

        planets = cls._load_bodies(payload["planets"], Planet, "planets")
        dwarf_planets = cls._load_bodies(payload.get("dwarf_planets", []), DwarfPlanet, "dwarf_planets")
        return cls(planets=planets, dwarf_planets=dwarf_planets)

    @classmethod
    def default(cls) -> SolarSystem:
        """Create the validated, built-in Solar System dataset."""
        planets = cls._load_bodies(_BUILTIN_BODY_DATA["planets"], Planet, "planets")
        dwarf_planets = cls._load_bodies(
            _BUILTIN_BODY_DATA["dwarf_planets"], DwarfPlanet, "dwarf_planets"
        )
        return cls(planets=planets, dwarf_planets=dwarf_planets)

    @staticmethod
    def _normalize_name(name: str) -> str:
        return name.strip().casefold() if isinstance(name, str) else ""

    def get_planet(self, name: str) -> Optional[Planet]:
        """Return a planet by name, ignoring case and surrounding spaces."""
        return self._planets.get(self._normalize_name(name))

    def get_dwarf_planet(self, name: str) -> Optional[DwarfPlanet]:
        """Return a dwarf planet by name, ignoring case and surrounding spaces."""
        return self._dwarf_planets.get(self._normalize_name(name))

    def get_body(self, name: str) -> Optional[CelestialBody]:
        """Return a planet or dwarf planet by name."""
        key = self._normalize_name(name)
        return self._planets.get(key) or self._dwarf_planets.get(key)

    def is_planet(self, name: str) -> bool:
        """Return whether the name belongs to the main planet list."""
        return self._normalize_name(name) in self._planets

    def list_planets(self) -> List[Planet]:
        """Return planets in their stored orbital order."""
        return list(self._planets.values())


class QueryEngine:
    """Validate and answer simple natural-language planet questions."""

    MAX_QUERY_LENGTH = 200

    def __init__(self, solar_system: SolarSystem) -> None:
        self.solar_system = solar_system

    @staticmethod
    def validate_query(query: str) -> str:
        """Normalize user input or raise an informative query error."""
        if not isinstance(query, str):
            raise InvalidQueryError("Query must be text.")
        cleaned = " ".join(query.strip().split())
        if not cleaned:
            raise InvalidQueryError("Please enter a non-empty question.")
        if len(cleaned) > QueryEngine.MAX_QUERY_LENGTH:
            raise InvalidQueryError(
                f"Query is too long ({len(cleaned)} characters; maximum is "
                f"{QueryEngine.MAX_QUERY_LENGTH})."
            )
        if not re.search(r"[a-zA-Z]", cleaned):
            raise InvalidQueryError("The question must contain letters.")
        return cleaned.casefold()

    def _find_mentioned_body(self, query: str) -> Optional[CelestialBody]:
        """Find a stored body name as a whole word in the question."""
        bodies = self.solar_system.list_planets()
        bodies.extend(self.solar_system._dwarf_planets.values())
        for body in bodies:
            if re.search(rf"\b{re.escape(body.name.casefold())}\b", query):
                return body
        return None

    def answer(self, query: str) -> str:
        """Answer a supported question about a stored body."""
        cleaned = self.validate_query(query)
        body = self._find_mentioned_body(cleaned)
        membership_question = re.search(
            r"\b(in the list|a planet|planet list|recognised planet|recognized planet)\b",
            cleaned,
        )

        if membership_question:
            if body is None:
                raise InvalidQueryError("Please name a planet or dwarf planet to check.")
            if self.solar_system.is_planet(body.name):
                return f"Yes, {body.name} is in the list of planets."
            return (
                f"No, {body.name} is not in the list of planets; it is classified as a "
                f"{body.classification.casefold()}."
            )

        if body is None:
            raise InvalidQueryError(
                "I could not find a planet name. Try Mercury through Neptune or Pluto."
            )

        if re.search(r"\b(moon|moons)\b", cleaned):
            return f"{body.name} has {body.moon_count} listed moon(s): {body.format_moons()}."
        if re.search(r"\b(mass|massive|heavy|weight)\b", cleaned):
            return f"{body.name} has a mass of {body.mass_1e24_kg:.7g} x 10^24 kg."
        if re.search(r"\b(distance|far|sun|orbit)\b", cleaned):
            return (
                f"{body.name} is at an average distance of "
                f"{body.distance_million_km:.4f} million km from the Sun."
            )

        details = body.describe()
        if isinstance(body, DwarfPlanet):
            return f"Note: {body.name} is classified as a dwarf planet.\n{details}"
        return details


class CLIApp:
    """Interactive text menu for the Solar System explorer."""

    def __init__(self, data_path: Optional[Path] = None) -> None:
        self.solar_system = (
            SolarSystem.default()
            if data_path is None
            else SolarSystem.from_json_file(data_path)
        )
        self.engine = QueryEngine(self.solar_system)

    def print_menu(self) -> None:
        """Display available commands."""
        print("\n=== Solar System Explorer ===")
        print("1. Ask a question")
        print("2. List planets")
        print("3. Show details for a planet")
        print("4. Exit")

    def handle_menu_choice(self, choice: str) -> bool:
        """Handle one menu selection; return False to exit."""
        cleaned = choice.strip() if isinstance(choice, str) else ""
        if cleaned == "1":
            try:
                print("\n" + self.engine.answer(input("Ask your question: ")))
            except InvalidQueryError as exc:
                print(f"\nInput error: {exc}")
            return True

        if cleaned == "2":
            print("\nPlanets in the Solar System:")
            for index, planet in enumerate(self.solar_system.list_planets(), start=1):
                print(
                    f"  {index}. {planet.name} "
                    f"({planet.distance_million_km:g} million km from the Sun)"
                )
            return True

        if cleaned == "3":
            name = input("Enter planet name: ").strip()
            if not name:
                print("\nInput error: Planet name cannot be blank.")
                return True
            planet = self.solar_system.get_planet(name)
            if name.casefold() == "sun":
                print("\nThe Sun is not a planet; it is a star.")
            elif planet is None:
                print(f"\n'{name}' is not in the main planet list.")
            else:
                print("\n" + planet.describe())
            return True

        if cleaned == "4":
            print("Goodbye.")
            return False

        print("\nInvalid menu option. Please enter a number from 1 to 4.")
        return True

    def run(self) -> None:
        """Run the menu until the user chooses to exit."""
        while True:
            self.print_menu()
            if not self.handle_menu_choice(input("Select an option (1-4): ")):
                break


def main() -> None:
    """Start the console application with its built-in dataset."""
    CLIApp().run()


if __name__ == "__main__":
    main()