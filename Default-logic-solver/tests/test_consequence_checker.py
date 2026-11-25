
from core.input_parser import parse_formula
from core.consequence_checker import ConsequenceChecker



extensions = [
    [
        parse_formula("Bird(x)"),
        parse_formula("Bird(x) -> Animal(x)")
    ],
    [
        parse_formula("Bird(x)"),
        parse_formula("Bird(x) -> Animal(x)"),
        parse_formula("~CanFly(x)")
    ]
]

checker = ConsequenceChecker()

# tests diff formulas 
formulas = [
    "Bird(x)",
    "Animal(x)",
    "CanFly(x)",
    "~CanFly(x)"
]

for text in formulas:

    formula = parse_formula(text)

    print("\nFormula:", text)
    print("Credulous:", checker.is_credulous(formula, extensions))
    print("Skeptical:", checker.is_skeptical(formula, extensions))
