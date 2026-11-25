from core.input_parser import parse_formula
from core.default_theory import Default, DefaultTheory
from core.extension_calculator import ExtensionCalculator

world = [
    parse_formula("Bird(x)")
]


d1 = Default(
    parse_formula("Bird(x)"),
    [parse_formula("Animal(x)")],
    parse_formula("Animal(x)")
)

d2 = Default(
    parse_formula("Animal(x)"),
    [parse_formula("NeedsFood(x)")],
    parse_formula("NeedsFood(x)")
)


theory = DefaultTheory(world, [d1, d2])


calculator = ExtensionCalculator()

extensions = calculator.calculate_all_extensions(theory)

print("Number of extensions:", len(extensions))

for i, extension in enumerate(extensions, 1):
    print(f"\nExtension {i}:")
    for formula in extension:
        print(formula)