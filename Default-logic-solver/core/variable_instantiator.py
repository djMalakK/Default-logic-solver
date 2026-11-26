from .formula_representation import (
    Variable, Constant, Atom,
    Not, And, Or, Implies, Iff
)


class VariableInstantiator:

    def instantiate_formula(self, formula, variable, individual):

        if isinstance(formula, Atom):

            arguments = []

            for argument in formula.arguments:

                if isinstance(argument, Variable):

                    if argument.name == variable:
                        #we replace the variable by the indivise p(x) => p(lina)
                        arguments.append(Constant(individual))
                    else:
                        # we keep it as it is the argument p(x)
                        arguments.append(argument)
                else:
                    arguments.append(argument)

            return Atom(formula.predicate, arguments)

        if isinstance(formula, Not):
            #recursive call we treat it normally
            return Not(self.instantiate_formula(
                formula.formula, variable, individual
            ))

        if isinstance(formula, And):
            left = self.instantiate_formula(formula.left, variable, individual)
            right = self.instantiate_formula(formula.right, variable, individual)
            return And(left, right)

        if isinstance(formula, Or):
            left = self.instantiate_formula(formula.left, variable, individual)
            right = self.instantiate_formula(formula.right, variable, individual)
            return Or(left, right)

        if isinstance(formula, Implies):
            left = self.instantiate_formula(formula.left, variable, individual)
            right = self.instantiate_formula(formula.right, variable, individual)
            return Implies(left, right)

        if isinstance(formula, Iff):
            left = self.instantiate_formula(formula.left, variable, individual)
            right = self.instantiate_formula(formula.right, variable, individual)
            return Iff(left, right)

        return formula