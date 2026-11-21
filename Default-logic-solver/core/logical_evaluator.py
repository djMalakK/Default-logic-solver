
from formula_representation import (
    Atom, Not, And, Or, Implies, Iff
)

from input_parser import parse_formula


class LogicalEvaluator:

    #Initialize the evaluator with known facts
    def __init__(self, world):
        self.world = world

    # Evaluate a logical formula
    def evaluate(self, formula):

        # Check an atomic formula for ex P i go to world and see if i find P on it 
        if isinstance(formula, Atom):

            for fact in self.world:
                if isinstance(fact, Atom):
                    if str(fact) == str(formula):
                        return True
            # didnt find 
            return False

        # Evaluate negation si il trouve formule mais que on a non formule il vas renvoyer false 
        if isinstance(formula, Not):
            return not self.evaluate(formula.formula)

        # Evaluate AND
        if isinstance(formula, And):
            # evaluer la partie droite toute seule return true or false 
            left = self.evaluate(formula.left)
            # evaluer la partie gauche aussi toute seule et retourne sois vrai sois faux 
            right = self.evaluate(formula.right)

            return left and right

        # Evaluate OR
        if isinstance(formula, Or):
            left = self.evaluate(formula.left)
            right = self.evaluate(formula.right)

            return left or right

        # Evaluate implication
        if isinstance(formula, Implies):
            left = self.evaluate(formula.left)
            right = self.evaluate(formula.right)

            return not left or right

        # Evaluate equivalence
        if isinstance(formula, Iff):
            left = self.evaluate(formula.left)
            right = self.evaluate(formula.right)

            return left == right

        raise ValueError("Unknown formula type")



world = [
    parse_formula("P"),
    parse_formula("Q") 
]


evaluator = LogicalEvaluator(world)


print(evaluator.evaluate(parse_formula("P")))
print(evaluator.evaluate(parse_formula("R")))
print(evaluator.evaluate(parse_formula("P & Q")))
print(evaluator.evaluate(parse_formula("P & R")))
print(evaluator.evaluate(parse_formula("P | R")))
print(evaluator.evaluate(parse_formula("P -> R")))
print(evaluator.evaluate(parse_formula("P <-> Q")))
