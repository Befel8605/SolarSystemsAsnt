# Test Plan: Solar System Explorer

## Objective

Verify that the program stores the eight planets with the expected data types, loads its JSON data safely, answers the requested question styles, and validates invalid queries. Confirm Pluto is not treated as one of the eight planets.

## Scope

Included: `CelestialBody`, `Planet`, `DwarfPlanet`, `SolarSystem`, `QueryEngine`, `CLIApp`, `data/planets.json`, and `test_solar_system.py`.

Excluded: a web interface, relational database, exhaustive moon catalogues, and astronomical precision beyond the approximate values supplied in the dataset.

## Test Cases

| ID | Component | Input or action | Expected result | Type |
|---|---|---|---|---|
| TC-01 | JSON loading | Load the supplied dataset | Eight `Planet` objects and Pluto as a `DwarfPlanet`; name is `str`, mass and distance are `float`, moons are a list | Automated |
| TC-02 | Query engine | `Tell me everything about Saturn?` | Response includes mass, distance, listed moon count, and sample moons | Automated |
| TC-03 | Query engine | `How massive is Neptune?` | Response includes Neptune's mass, `102.4092 x 10^24 kg` | Automated |
| TC-04 | Planet membership | `Is Pluto in the list of planets?` | Response says no and identifies Pluto as a dwarf planet | Automated |
| TC-05 | Moon query | `How many moons does Earth have?` | Response says Earth has one listed moon, the Moon | Automated |
| TC-06 | Lookup | Look up `  eArTh ` | Earth is found despite case and surrounding spaces | Automated |
| TC-07 | Query validation | Empty, whitespace-only, numeric-only, unknown body, or overlong question | `InvalidQueryError` with a clear message | Automated |
| TC-08 | File validation | Load a missing file | `DataValidationError` is raised cleanly | Automated |
| TC-09 | Data validation | Load negative or non-finite mass | `DataValidationError` is raised | Automated |
| TC-10 | Menu validation | Enter `9` or `abc` at the menu | Invalid-option message is displayed; menu remains active | Manual |
| TC-11 | Menu exit | Choose `4` | Goodbye message is displayed and the menu loop exits | Manual |

## Execution

Run automated tests from the project directory with:

```text
python -m unittest discover -v
```

Start the interactive application with:

```text
python solar_system.py
```

## Data Source

Planet values and the selected sample moons are based on the Solar System tables in [Wikipedia's Solar System article](https://en.wikipedia.org/wiki/Solar_System). The moon lists are intentionally representative rather than exhaustive.