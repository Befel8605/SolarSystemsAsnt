"""Automated tests for Solar System data loading and queries."""

import json
import tempfile
import unittest
from pathlib import Path

from solar_system import (
    DataValidationError,
    InvalidQueryError,
    Planet,
    QueryEngine,
    SolarSystem,
)


class TestSolarSystem(unittest.TestCase):
    """Cover valid data, common questions, and invalid input handling."""

    def setUp(self) -> None:
        data_file = Path(__file__).resolve().parent / "data" / "planets.json"
        self.solar_system = SolarSystem.from_json_file(data_file)
        self.engine = QueryEngine(self.solar_system)

    def test_load_planets_and_types(self) -> None:
        earth = self.solar_system.get_planet("Earth")
        self.assertIsInstance(earth, Planet)
        self.assertIsNotNone(earth)
        assert earth is not None
        self.assertIsInstance(earth.name, str)
        self.assertIsInstance(earth.mass_1e24_kg, float)
        self.assertIsInstance(earth.distance_million_km, float)
        self.assertIsInstance(earth.moons, list)
        self.assertEqual(len(self.solar_system.list_planets()), 8)

    def test_tell_me_everything_about_saturn(self) -> None:
        response = self.engine.answer("Tell me everything about Saturn?")
        self.assertIn("Saturn:", response)
        self.assertIn("Titan", response)
        self.assertIn("1433.53", response)

    def test_how_massive_is_neptune(self) -> None:
        response = self.engine.answer("How massive is Neptune?")
        self.assertIn("Neptune", response)
        self.assertIn("102.4092", response)

    def test_is_pluto_in_list_of_planets(self) -> None:
        response = self.engine.answer("Is Pluto in the list of planets?")
        self.assertIn("No", response)
        self.assertIn("Pluto", response)
        self.assertIn("dwarf planet", response.casefold())
        self.assertIsNone(self.solar_system.get_planet("Pluto"))

    def test_how_many_moons_does_earth_have(self) -> None:
        response = self.engine.answer("How many moons does Earth have?")
        self.assertIn("Earth has 1 listed moon(s): Moon.", response)

    def test_planet_lookup_ignores_case_and_spaces(self) -> None:
        self.assertIsNotNone(self.solar_system.get_planet("  eArTh "))

    def test_empty_numeric_and_unknown_queries_raise_error(self) -> None:
        for query in ("", "   ", "12345", "What about Zorgon?"):
            with self.subTest(query=query):
                with self.assertRaises(InvalidQueryError):
                    self.engine.answer(query)

    def test_overlong_query_raises_error(self) -> None:
        with self.assertRaises(InvalidQueryError):
            self.engine.answer("Earth " + "x" * QueryEngine.MAX_QUERY_LENGTH)

    def test_missing_data_file_raises_error(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            missing_file = Path(temp_dir) / "missing.json"
            with self.assertRaises(DataValidationError):
                SolarSystem.from_json_file(missing_file)

    def test_invalid_mass_raises_error(self) -> None:
        payload = {
            "planets": [
                {
                    "name": "Mars",
                    "mass_1e24_kg": -5,
                    "distance_million_km": 227.94,
                    "moons": [],
                }
            ]
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            bad_file = Path(temp_dir) / "bad.json"
            bad_file.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(DataValidationError):
                SolarSystem.from_json_file(bad_file)

    def test_non_finite_mass_raises_error(self) -> None:
        payload = {
            "planets": [
                {
                    "name": "Mars",
                    "mass_1e24_kg": float("nan"),
                    "distance_million_km": 227.94,
                    "moons": [],
                }
            ]
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            bad_file = Path(temp_dir) / "bad.json"
            bad_file.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(DataValidationError):
                SolarSystem.from_json_file(bad_file)


if __name__ == "__main__":
    unittest.main()