# Solar System Explorer

A small, menu-driven Python program for exploring the eight planets and Pluto.

## Run

The default planet and dwarf-planet records are built into `solar_system.py`, so
the program has no runtime data-file dependency:

```text
python solar_system.py
```

Run the automated tests with:

```text
python -m unittest discover -v
```

`SolarSystem.from_json_file()` remains available for explicitly loading and
validating a custom JSON dataset, but it is not needed to run the default app.

## Data attribution

Planet masses, average distances from the Sun, and selected sample moons are
based on [Wikipedia's Solar System article](https://en.wikipedia.org/wiki/Solar_System).
The moon lists are representative samples, not exhaustive catalogues. Relevant
Stack Overflow references for keyword matching and command-line testing are
listed in comments in `solar_system.py`.