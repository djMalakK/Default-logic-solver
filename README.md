# Default Logic Solver

A Python application for building and solving **Reiter's Default Logic theories**. The project provides a graphical interface for defining logical facts and default rules, checking consistency, computing extensions, and evaluating logical consequences.

## Overview

Default Logic is a non-monotonic logic formalism that allows reasoning with assumptions that may be withdrawn when they conflict with known information.

A default theory is represented by:

\[
T = (W, D)
\]

where:

- **W (World):** A set of logical facts and formulas.
- **D (Defaults):** A set of default rules.
- **Extensions:** Consistent sets of formulas obtained by applying applicable defaults.

The application allows users to construct a theory interactively and analyze its possible extensions.
![Default Logic Solver Interface](Default-logic-solver/docs/screenshot.png)
![Default Logic Solver Interface](Default-logic-solver/docs/screenshot2.png)


## Features

- Graphical user interface built with Python and Tkinter.
- Interactive creation and management of logical facts.
- Definition of default rules using prerequisites, justifications, and conclusions.
- Logical formula parser.
- Support for propositional connectives:
  - Negation: `~`
  - Conjunction: `&`
  - Disjunction: `|`
  - Implication: `->`
  - Equivalence: `<->`
- Consistency checking of the initial world.
- Computation of default logic extensions.
- Credulous consequence checking.
- Skeptical consequence checking.
- Loading and saving theories in JSON format.
- Built-in examples covering several default logic scenarios.

## Project Structure

```text
Default-logic-solver/
│
├── app/
│   └── controller.py
│
├── core/
│   ├── consequence_checker.py
│   ├── default_theory.py
│   ├── explanation_generator.py
│   ├── extension_calculator.py
│   ├── formula_representation.py
│   ├── grounding.py
│   ├── input_parser.py
│   ├── input_validator.py
│   ├── logical_evaluator.py
│   ├── theory_file_manager.py
│   └── variable_instantiator.py
│
├── data/
│   ├── A.json
│   ├── bird(x).json
│   └── theory.json
│
├── docs/
│   └── report.pdf
│
├── gui/
│   └── main_window.py
│
├── tests/
│   └── ...
│
├── main.py
├── requirements.txt
└── README.md
```

### Main Components

| Component | Description |
|---|---|
| `main.py` | Application entry point. |
| `gui/main_window.py` | Implements the graphical interface. |
| `app/controller.py` | Connects the interface to the reasoning engine. |
| `core/input_parser.py` | Parses logical formulas. |
| `core/formula_representation.py` | Defines the representation of logical formulas and terms. |
| `core/logical_evaluator.py` | Evaluates formulas and checks logical consistency. |
| `core/default_theory.py` | Represents default rules and default theories. |
| `core/extension_calculator.py` | Computes candidate extensions and validates them. |
| `core/consequence_checker.py` | Checks credulous and skeptical consequences. |
| `core/grounding.py` | Instantiates variables using constants found in the theory. |
| `core/theory_file_manager.py` | Saves and loads theories in JSON format. |
| `core/explanation_generator.py` | Reports whether a formula holds in the computed extensions. |

## Installation

### Requirements

- Python 3
- Tkinter

The project does not require additional Python packages according to the current `requirements.txt`.

Tkinter is generally included with Python installations. On some Linux distributions, it may need to be installed separately.

### Clone the Repository

```bash
git clone https://github.com/djMalakK/Default-logic-solver.git
cd Default-logic-solver
```

### Run the Application

```bash
python main.py
```

The graphical interface will open, allowing you to create and analyze a default logic theory.

## How to Use

### 1. Define the World (W)

Enter the initial facts and logical formulas.

Example:

```text
Bird(Tweety)
```

### 2. Define Default Rules (D)

A default rule is represented by three components:

- Prerequisite
- Justifications
- Conclusion

The theoretical notation is:
  <img width="10246" height="2268" alt="image" src="https://github.com/user-attachments/assets/3fd9f235-b900-4a41-b3b5-c09b107a8a3f" />


Example:

```text
Prerequisite: Bird(x)
Justifications: CanFly(x)
Conclusion: CanFly(x)
```

This rule means that if an individual is a bird, and assuming that it can fly is consistent with the current theory, we may conclude that it can fly.

### 3. Generate Extensions

Use the **Generate Extensions** operation to compute the extensions of the current theory.

The result displays the formulas belonging to each extension.

### 4. Check Logical Consequences

Enter a formula in the query field.

The application can determine whether the formula is:

- **Credulous consequence:** The formula is true in at least one extension.
- **Skeptical consequence:** The formula is true in every extension.

### 5. Save or Load a Theory

The application supports saving and loading theories using JSON files.

A theory file contains the world and the default rules.

## Example

Consider the following theory:

**World:**

```text
Bird(Tweety)
```

**Default rule:**

```text
Bird(x) : CanFly(x) / CanFly(x)
```

The solver can instantiate the rule for Tweety and derive:

```text
CanFly(Tweety)
```

provided that the prerequisite is satisfied and the justification is consistent with the current extension.

## Testing

The project contains test and demonstration scripts in the `tests/` directory.

Run the tests with:

```bash
python -m pytest -q
```

The current test suite includes checks and demonstrations for formula parsing, logical evaluation, extension calculation, consequence checking, theory representation, and JSON theory management.

## Implementation Notes

The current implementation uses a logical evaluator based on enumerating possible truth assignments.

Extension calculation also explores combinations of default rules and validates the resulting candidates.

Consequently, the current implementation is intended primarily for educational purposes and relatively small default logic theories.

The computational cost can increase significantly when the number of logical atoms or default rules grows.

## Future Improvements

Possible improvements include:

- More efficient consistency checking using SAT solvers.
- Optimization of extension computation.
- Improved handling of larger theories.
- More comprehensive automated tests.
- Better support for complex first-order formulas and variable grounding.
- Exporting computed extensions and explanations.

## Authors

This project was developed collaboratively by:

- **Djelili Malak Kaouter** — [GitHub Profile](https://github.com/djMalakK)
- ** Delhoum Lina Fatmazhora ** — [GitHub Profile](https://github.com/linadelh)

GitHub Repository: [Default-logic-solver](https://github.com/djMalakK/Default-logic-solver)
