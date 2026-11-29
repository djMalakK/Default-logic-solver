from core.variable_instantiator import VariableInstantiator
from core.input_parser import parse_formula

instantiator = VariableInstantiator()


formula = parse_formula("Bird(x)")
result = instantiator.instantiate_formula(formula, "x", "tweety")
print("Test 1:", result)


formula = parse_formula("~student(x)")
result = instantiator.instantiate_formula(formula, "x", "lilo")
print("Test 2:", result)


formula = parse_formula("Bird(x) & CanFly(x)")
result = instantiator.instantiate_formula(formula, "x", "mohamed")
print("Test 3:", result)


formula = parse_formula("Parent(x, y)")
result = instantiator.instantiate_formula(formula, "x", "yassine")
print("Test 4:", result)




formula = instantiator.instantiate_formula(formula, "x", "Lina")
formula = instantiator.instantiate_formula(formula, "y", "Karim")







