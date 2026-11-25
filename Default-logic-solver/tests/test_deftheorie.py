from core.formula_representation import Atom , Variable , Constant
from core.default_theory import Default, DefaultTheory


bird = Atom("Bird", [Constant("tweety")])
fly = Atom("Fly", [Variable("x")])

default = Default(bird, [fly], fly)

theory = DefaultTheory([bird], [default])

print(theory)
