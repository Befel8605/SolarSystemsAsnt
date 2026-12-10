# Solar System Explorer

A Python program with a text menu for exploring the eight planets and Pluto.

## Run

The default planet and dwarf planet records are built into `solar_system.py`, so
the program has no runtime data file dependency:

```text
python solar_system.py
```

Run the automated tests with:

```text
python -m unittest discover -v
```

`SolarSystem.from_json_file()` remains available for loading and validating a
custom JSON dataset, although it is not required for the default application.

## Data attribution

Planet masses, average distances from the Sun and selected sample moons are
based on the Solar System data reported by Wikipedia (n.d.). The moon lists are
representative samples rather than exhaustive catalogues. Stack Overflow
contributor posts informed the query matching and command line testing patterns;
these sources are identified in comments in `solar_system.py`.

## References

Stack Overflow contributors (n.d.) 'Matching stored keywords/phrases in text', available at: https://stackoverflow.com/questions/1846833/matching-stored-keywords-phrases-in-text (accessed: 10 December 2026).

Stack Overflow contributors (n.d.) 'Unit testing assertions in command-line applications with Click', available at: https://stackoverflow.com/questions/60204007/unit-testing-assertions-in-command-line-applications-with-click (accessed: 10 December 2026).

Wikipedia contributors (n.d.) 'Solar System', available at: https://en.wikipedia.org/wiki/Solar_System (accessed: 10 December 2026).