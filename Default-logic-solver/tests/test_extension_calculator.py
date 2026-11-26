
from core.input_parser import parse_formula
from core.default_theory import Default, DefaultTheory
from core.extension_calculator import ExtensionCalculator


def test_extension_calculator():

   
    world = [
        parse_formula("Bird(Tweety)")
    ]

   
    default1 = Default(
        parse_formula("Bird(Tweety)"),
        [parse_formula("CanFly(Tweety)")],
        parse_formula("CanFly(Tweety)")
    )

  
    default2 = Default(
        parse_formula("Bird(Tweety)"),
        [parse_formula("~CanFly(Tweety)")],
        parse_formula("~CanFly(Tweety)")
    )
 
    theory = DefaultTheory(world, [default1, default2])


    calculator = ExtensionCalculator()

  
    extensions = calculator.calculate_all_extensions(theory)
    print("Number of extensions:", len(extensions))

    for i, extension in enumerate(extensions, 1):
        print(f"\nExtension {i}:")

        for formula in extension:
            print(formula)


if __name__ == "__main__":
    test_extension_calculator()
