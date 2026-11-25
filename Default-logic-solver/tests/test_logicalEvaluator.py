
from core.logical_evaluator import LogicalEvaluator 
from core.input_parser import (parse_formula)


#test
evaluator = LogicalEvaluator()

world = [
        parse_formula("P"),
        parse_formula("P -> Q"),
        parse_formula("~Q")
    ]

result = evaluator.is_consistent(world)
print("Is W consistent?", result)