# Test Plan: Solar System Explorer

## Objective

Verify that the program loads the eight planets and Pluto from the JSON data file, answers the specified question styles and validates invalid queries. Confirm that Pluto is not treated as one of the eight planets.

## Scope

Included: `CelestialBody`, `Planet`, `DwarfPlanet`, `SolarSystem`, `QueryEngine`, `CLIApp`, `data/planets.json`, and `tests/test_solar_system.py`. The application loads and validates the packaged JSON dataset.

Excluded: a web interface, relational database, exhaustive moon catalogues, and astronomical precision beyond the approximate values supplied in the dataset.

## Test Cases

| ID | Component | Input or action | Expected result | Type |
|---|---|---|---|---|
| TC-01 | JSON data | Load the packaged `data/planets.json` file | Eight `Planet` objects and Pluto as a `DwarfPlanet`; name is `str`, mass and distance are `float`, moons are a list | Automated |
| TC-02 | CLI startup | Construct `CLIApp()` without a data path | The app loads the packaged JSON file and contains the eight planets and Pluto | Automated |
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
| TC-13 | Startup data error | Start the application with an invalid or missing JSON file | A clear startup data error is displayed | Automated |
| TC-14 | Menu validation | Enter `9` or `abc` at the menu | Invalid-option message is displayed; menu remains active | Manual |
| TC-15 | Sun lookup | Enter `Sun` at option 3 | The result states that the Sun is not a planet and is a star | Automated |
| TC-16 | Menu exit | Choose `4` | Goodbye message is displayed and the menu loop exits | Manual |
| TC-17 | Standalone startup | Run `python path\to\solar_system.py` with another working directory while retaining the `data` folder beside the script | Menu starts and loads the packaged data | Manual |

## Execution

Run automated tests from the project directory with:

```text
python -m unittest discover -v
```

Start the interactive application with:

```text
python solar_system.py
```

## Data sources

Planet masses, average distances from the Sun and selected sample moons in
`data/planets.json` are based on the Solar System data reported by Wikipedia
contributors (n.d.). The moon lists are representative rather than exhaustive.

## References

Stack Overflow contributors (n.d.) 'Matching stored keywords/phrases in text', available at: https://stackoverflow.com/questions/1846833/matching-stored-keywords-phrases-in-text (accessed: 10 December 2026).

Stack Overflow contributors (n.d.) 'Unit testing assertions in command-line applications with Click', available at: https://stackoverflow.com/questions/60204007/unit-testing-assertions-in-command-line-applications-with-click (accessed: 10 December 2026).

Wikipedia contributors (n.d.) 'Solar System', available at: https://en.wikipedia.org/wiki/Solar_System (accessed: 10 December 2026).

## Blackboard submission packaging

Submit the project as a single ZIP archive through Blackboard. Include
`solar_system.py`, `data/planets.json`, the `tests/` folder, `test_plan.md`,
`README.md` and `LICENSE`. Exclude Git metadata and editor or cache folders.