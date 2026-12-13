# RegexVerify

Research-based regular expression matching and correctness analysis in Python.

## Research foundation

Christoph Walther (2026), *Formally Verified Matching of Regular Expressions*, Journal of Automated Reasoning, Springer.

[Original paper](https://doi.org/10.1007/s10817-026-09761-0)

## Methodology

Regular expressions are represented as tuples. The Dagger procedure produces matching alternatives, and Yi's recursive matching algorithm decides language membership without relying on Python's regex engine. An independent bounded language generator checks soundness and completeness.

## Features

- Direct matching using the selected research algorithm
- Recursive matching tree and educational DFA visualization
- Tkinter desktop interface
- Automated bounded correctness analysis

## Run

Requires Python 3 with Tkinter. No third-party Python packages required.

    python gui.py
    python test_cases.py
    python verification.py

## Project structure

| File | Purpose |
|---|---|
| main.py | Matching and Dagger |
| semantics.py | Independent bounded language semantics |
| verification.py | Soundness and completeness checks |
| test_cases.py | Basic tests |
| matching_tree.py | Recursive call visualization |
| automata.py | Educational DFA visualization |
| gui.py | Desktop interface |

## Results

Recorded results from the student's local implementation: 15 basic tests and 1,270 bounded checks passed, with zero soundness and completeness errors. The bounded domain consists of ten expressions and all 127 words over {a,b} of lengths 0–6.

## Scope

This is a Python implementation of the selected matching algorithm, not a reproduction of the complete VeriFun mathematical proof or all the paper's comparative experiments. Bounded tests do not establish universal correctness. DFA visualization is an educational extension. Visualization size is limited.

## Developer

Radwa Ahmed Elsady — CS311, Introduction to Theoretical Computer Science.
