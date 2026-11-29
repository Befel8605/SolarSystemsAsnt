# Test Plan: Solar System Explorer

## Objective

Verify that the program creates the eight planets and Pluto from its built-in data, answers the requested question styles, and validates invalid queries. Confirm Pluto is not treated as one of the eight planets.

## Scope

Included: `CelestialBody`, `Planet`, `DwarfPlanet`, `SolarSystem`, `QueryEngine`, `CLIApp`, and `test_solar_system.py`. The application uses records hard-coded in `solar_system.py`; its optional JSON loader is tested separately.

Excluded: a web interface, relational database, exhaustive moon catalogues, and astronomical precision beyond the approximate values supplied in the dataset.

## Test Cases

| ID | Component | Input or action | Expected result | Type |
|---|---|---|---|---|
| TC-01 | Built-in data | Create the default `SolarSystem` | Eight `Planet` objects and Pluto as a `DwarfPlanet`; name is `str`, mass and distance are `float`, moons are a list | Automated |
| TC-02 | CLI startup | Construct `CLIApp()` without a data path | The app has the eight planets and Pluto without reading an external data file | Automated |
| TC-03 | Query engine | `Tell me everything about Saturn?` | Response includes mass, distance, listed moon count, and sample moons | Automated |
| TC-04 | Query engine | `How massive is Neptune?` | Response includes Neptune's mass, `102.4092 x 10^24 kg` | Automated |
| TC-05 | Query engine | `What is the mass of Saturn?` | Response includes Saturn's mass, `568.317 x 10^24 kg` | Automated |
| TC-06 | Planet membership | `Is Pluto in the list of planets?` | Response says no and identifies Pluto as a dwarf planet | Automated |
| TC-07 | Dwarf planet details | `Tell me about Pluto` and `Tell me everything about Pluto?` | Both responses include Pluto's details and identify it as a dwarf planet | Automated |
| TC-08 | Moon query | `How many moons does Earth have?` | Response says Earth has one listed moon, the Moon | Automated |
| TC-09 | Lookup | Look up `  eArTh ` | Earth is found despite case and surrounding spaces | Automated |
| TC-10 | Query validation | Empty, whitespace-only, numeric-only, unknown body, or overlong question | `InvalidQueryError` with a clear message | Automated |
| TC-11 | Optional JSON loader | Load a missing file | `DataValidationError` is raised cleanly | Automated |
| TC-12 | Data validation | Load negative or non-finite mass | `DataValidationError` is raised | Automated |
| TC-13 | Menu validation | Enter `9` or `abc` at the menu | Invalid-option message is displayed; menu remains active | Manual |
| TC-14 | Menu exit | Choose `4` | Goodbye message is displayed and the menu loop exits | Manual |
| TC-15 | Standalone startup | Run `python path\to\solar_system.py` with another working directory | Menu starts without requiring a data file beside the script or in the working directory | Manual |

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

Planet masses, average distances from the Sun, and selected sample moons in `solar_system.py` are based on the Solar System tables in [Wikipedia's Solar System article](https://en.wikipedia.org/wiki/Solar_System). The moon lists are intentionally representative rather than exhaustive.

## Blackboard packaging

The program itself runs from `solar_system.py` without the separate JSON data file. For assessment, include the source, automated tests, and this test plan if the assignment requests them. Whether Blackboard accepts a ZIP archive or requires individual files is controlled by the course's assignment settings; check the assignment upload instructions before submitting rather than assuming one format.