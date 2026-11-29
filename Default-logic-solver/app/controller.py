
from core.input_parser import parse_formula
from core.default_theory import Default, DefaultTheory
from core.logical_evaluator import LogicalEvaluator
from core.extension_calculator import ExtensionCalculator
from core.consequence_checker import ConsequenceChecker
from core.grounding import ground_theory

TRUE_FORMULA = "Top | ~Top"


def _parse_world(world_texts):
    world = []
    for text in world_texts:
        text = text.strip()
        if not text:
            continue
        try:
            world.append(parse_formula(text))
        except ValueError as error:
            raise ValueError(
                f"Invalid formula in World: {text}"
            ) from error

    return world

def build_theory(world_texts, default_rows):
    world = _parse_world(world_texts)
    defaults = []
    for index, row in enumerate(default_rows, start=1):
        if len(row) != 3:
            raise ValueError(
                f"Default D{index} must contain three fields." )

        prerequisite_text, justifications_text, conclusion_text = (
            value.strip() for value in row )

        if not prerequisite_text:
            prerequisite_text = TRUE_FORMULA

        if not justifications_text:
            raise ValueError(
                f"Default D{index} has empty justifications.")

        if not conclusion_text:
            raise ValueError(
                f"Default D{index} has an empty conclusion."  )

        try:
            prerequisite = parse_formula(prerequisite_text)
            conclusion = parse_formula(conclusion_text)
            justifications = []
            for justification_text in justifications_text.split(","):
                justification_text = justification_text.strip()
                if not justification_text:
                    raise ValueError(
                        "An empty justification was provided." )

                justifications.append(
                    parse_formula(justification_text) )

            defaults.append(
                Default(prerequisite, justifications, conclusion) )

        except ValueError as error:
            raise ValueError(
                f"Invalid formula in Default D{index}: {error}" ) from error

    return DefaultTheory(world, defaults)


def check_consistency(world_texts):
    world = _parse_world(world_texts)

    world, _ = ground_theory(world, [])

    return LogicalEvaluator().is_consistent(world)


def generate_extensions(world_texts, default_rows):
    theory = build_theory(world_texts, default_rows)

    theory.world, theory.defaults = ground_theory(
        theory.world, theory.defaults )

    if not LogicalEvaluator().is_consistent(theory.world):
        return []

    calculator = ExtensionCalculator()
    all_extensions = calculator.calculate_all_extensions(theory)

    unique_extensions = []

    for extension in all_extensions:
        already_found = any(
            calculator.are_equivalent(extension, other)
            for other in unique_extensions  )

        if not already_found:
            unique_extensions.append(extension)

    return unique_extensions

def _parse_query(query_text):
    query_text = query_text.strip()

    if not query_text:
        raise ValueError("Please enter a formula to query.")

    try:
        return parse_formula(query_text)
    except ValueError as error:
        raise ValueError(
            f"Invalid query formula: {query_text}"
        ) from error


def check_skeptical_consequence(world_texts, default_rows, query_text):
    formula = _parse_query(query_text)
    extensions = generate_extensions(world_texts, default_rows)

    if not extensions:
        return False

    return ConsequenceChecker().is_skeptical(formula, extensions)


def check_credulous_consequence(world_texts, default_rows, query_text):
    formula = _parse_query(query_text)
    extensions = generate_extensions(world_texts, default_rows)
    if not extensions:
        return False

    return ConsequenceChecker().is_credulous(formula, extensions)