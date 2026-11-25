from core.theory_file_manager import TheoryFileManager
from core.default_theory import Default, DefaultTheory
from core.input_parser import parse_formula


world = [parse_formula("Bird(x)")]

defaults = [
    Default(
        parse_formula("Bird(x)"),
        [parse_formula("CanFly(x)")],
        parse_formula("CanFly(x)")
    )
]

theory = DefaultTheory(world, defaults)

manager = TheoryFileManager()

manager.save_theory(theory, "theory.json")

loaded_theory = manager.load_theory("theory.json")

print(loaded_theory)