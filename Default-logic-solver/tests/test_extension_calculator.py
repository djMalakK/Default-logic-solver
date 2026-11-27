from core.input_parser import parse_formula
from core.default_theory import DefaultTheory
from core.extension_calculator import ExtensionCalculator


def test_direct_contradiction():

    world = [
        parse_formula("Bird(tweety)"),
        parse_formula("CanFly(tweety)"),
        parse_formula("~CanFly(tweety)")
    ]

    theory = DefaultTheory(world, [])

    calculator = ExtensionCalculator()
    extensions = calculator.calculate_all_extensions(theory)

    print("Number of extensions:", len(extensions))

    for i, extension in enumerate(extensions, 1):
        print(f"\nExtension {i}:")
        for formula in extension:
            print(" •", formula)


if __name__ == "__main__":
    test_direct_contradiction()