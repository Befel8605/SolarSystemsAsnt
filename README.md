# Solar System Explorer

A Python program with a text menu for exploring the eight planets and Pluto.
Planet and moon records are stored in `data/planets.json`, separately from the
application classes and query logic in `solar_system.py`.

## Run

Run the application from the project directory:

```text
python solar_system.py
```

The automated tests are stored in `tests/`. Run them from the project directory:

```text
python -m unittest discover -v
```

The default data path is resolved relative to `solar_system.py`, so the
application can be started from a different working directory as long as the
`data/` folder is kept beside the script. `SolarSystem.from_json_file()` can
also load and validate another JSON dataset.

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