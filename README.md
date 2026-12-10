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
based on data reported by Wikipedia contributors (n.d.). The moon lists are
representative samples rather than exhaustive catalogues. A Stack Overflow
discussion informed the query keyword matching (Bowden, 2009); it is cited in
`solar_system.py`.

## Implementation references

The program is based primarily on concepts practised in the module's Codio
exercises (Sheffield Hallam University, n.d.). Further reading on the
implementation includes object-oriented design (Real Python, n.d.-b),
exception handling (Real Python, n.d.-c), JSON data (Real Python, n.d.-f),
file paths (Real Python, n.d.-d), regular expressions (Real Python, n.d.-e)
and automated testing (Real Python, n.d.-a).

Python documentation supports details about the standard library APIs used.
The references cover built-in functions (Python Software Foundation, n.d.-a),
classes (n.d.-b), context managers (n.d.-c), collections (n.d.-d), exceptions
(n.d.-e), JSON (n.d.-f), numeric checks (n.d.-g), paths (n.d.-h), regular
expressions (n.d.-i), temporary files (n.d.-j), type hints (n.d.-k) and test
utilities (n.d.-l, n.d.-m).

## References

Bowden, G. (2009) 'matching stored keywords/phrases in text'. Stack Overflow. Available at: https://stackoverflow.com/questions/1846833/matching-stored-keywords-phrases-in-text (Accessed: 10 December 2026).

Python Software Foundation (n.d.-a) 'Built-in functions'. Python 3 documentation. Available at: https://docs.python.org/3/library/functions.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-b) 'Classes'. The Python Tutorial. Available at: https://docs.python.org/3/tutorial/classes.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-c) 'contextlib: utilities for with-statement contexts'. Python 3 documentation. Available at: https://docs.python.org/3/library/contextlib.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-d) 'Data structures'. The Python Tutorial. Available at: https://docs.python.org/3/tutorial/datastructures.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-e) 'Errors and exceptions'. The Python Tutorial. Available at: https://docs.python.org/3/tutorial/errors.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-f) 'json: JSON encoder and decoder'. Python 3 documentation. Available at: https://docs.python.org/3/library/json.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-g) 'math: Mathematical functions'. Python 3 documentation. Available at: https://docs.python.org/3/library/math.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-h) 'pathlib: Object-oriented filesystem paths'. Python 3 documentation. Available at: https://docs.python.org/3/library/pathlib.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-i) 're: regular expression operations'. Python 3 documentation. Available at: https://docs.python.org/3/library/re.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-j) 'tempfile: Generate temporary files and directories'. Python 3 documentation. Available at: https://docs.python.org/3/library/tempfile.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-k) 'typing: Support for type hints'. Python 3 documentation. Available at: https://docs.python.org/3/library/typing.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-l) 'unittest: Unit testing framework'. Python 3 documentation. Available at: https://docs.python.org/3/library/unittest.html (Accessed: 10 December 2026).

Python Software Foundation (n.d.-m) 'unittest.mock: Mock object library'. Python 3 documentation. Available at: https://docs.python.org/3/library/unittest.mock.html (Accessed: 10 December 2026).

Real Python (n.d.-a) 'Getting Started With Testing in Python'. Real Python. Available at: https://realpython.com/python-testing/ (Accessed: 10 December 2026).

Real Python (n.d.-b) 'Python Classes: The Power of Object-Oriented Programming'. Real Python. Available at: https://realpython.com/python-classes/ (Accessed: 10 December 2026).

Real Python (n.d.-c) 'Python Exceptions: An Introduction'. Real Python. Available at: https://realpython.com/python-exceptions/ (Accessed: 10 December 2026).

Real Python (n.d.-d) 'Python's pathlib Module: Taming the File System'. Real Python. Available at: https://realpython.com/python-pathlib/ (Accessed: 10 December 2026).

Real Python (n.d.-e) 'Regular Expressions: Regexes in Python (Part 1)'. Real Python. Available at: https://realpython.com/regex-python/ (Accessed: 10 December 2026).

Real Python (n.d.-f) 'Working With JSON Data in Python'. Real Python. Available at: https://realpython.com/python-json/ (Accessed: 10 December 2026).

Sheffield Hallam University (n.d.) 'Week 7: Storing and manipulating data about the solar system'. Fundamentals of Computing (55-709695), Codio course materials. Available to enrolled students via Codio (Accessed: 10 December 2026).

Wikipedia contributors (n.d.) 'Solar System'. Wikipedia. Available at: https://en.wikipedia.org/wiki/Solar_System (Accessed: 10 December 2026).

## Appendix: AI transparency statement

**AITS descriptor: 2, AI for shaping.**

I developed the Solar System program and made the decisions about its features
and structure. I used an AI tool for specific support, including discussing
ways to organise the data and tests, improving some input handling, and
reviewing the test plan and documentation. I assessed the suggestions, refined
the changes included in the submission, and ran the automated tests. The
solution reflects my work and decisions, with AI assistance limited to these
focused tasks.