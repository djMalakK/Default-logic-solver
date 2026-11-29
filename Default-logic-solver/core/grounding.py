
from itertools import product

from .formula_representation import (
    Variable, Constant, Atom,
    Not, And, Or, Implies, Iff
)
from .variable_instantiator import VariableInstantiator
from .default_theory import Default


def collect_terms(formula, constants, variables):

    if isinstance(formula, Atom):

        for argument in formula.arguments:

            if isinstance(argument, Constant):
                constants.add(argument.name)

            elif isinstance(argument, Variable):
                variables.add(argument.name)

    elif isinstance(formula, Not):

        collect_terms(formula.formula, constants, variables)

    elif isinstance(formula, (And, Or, Implies, Iff)):

        collect_terms(formula.left, constants, variables)
        collect_terms(formula.right, constants, variables)


def ground_theory(world, defaults):

    constants = set()
    variables = set()

    # 1. Collect constants and variables from the world
    for formula in world:
        collect_terms(formula, constants, variables)

    # 2. Collect constants and variables from defaults
    for default in defaults:

        parts = [
            default.prerequisite,
            *default.justifications,
            default.conclusion
        ]

        for formula in parts:
            collect_terms(formula, constants, variables)

    constants = sorted(constants)

    # 3. Create the variable instantiator
    instantiator = VariableInstantiator()

    # 4. Generate all possible mappings for a group of formulas
    def generate_mappings(formulas):

        used_constants = set()
        variables = set()

        for formula in formulas:
            collect_terms(formula, used_constants, variables)

        variables = sorted(variables)

        if not variables or not constants:
            return [{}]

        return [
            dict(zip(variables, combination))
            for combination in product(
                constants,
                repeat=len(variables)
            )
        ]

    # 5. Apply a mapping to a formula
    def substitute(formula, mapping):

        for variable, individual in mapping.items():

            formula = instantiator.instantiate_formula(
                formula,
                variable,
                individual
            )

        return formula

    # 6. Generate all ground formulas for the world
    new_world = []

    for formula in world:

        for mapping in generate_mappings([formula]):

            new_world.append(
                substitute(formula, mapping)
            )

    # 7. Generate all ground defaults
    new_defaults = []

    for default in defaults:

        parts = [
            default.prerequisite,
            *default.justifications,
            default.conclusion
        ]

        for mapping in generate_mappings(parts):

            new_defaults.append(
                Default(
                    substitute(default.prerequisite, mapping),

                    [
                        substitute(justification, mapping)
                        for justification in default.justifications
                    ],

                    substitute(default.conclusion, mapping)
                )
            )

    # 8. Return the grounded theory
    return new_world, new_defaults
