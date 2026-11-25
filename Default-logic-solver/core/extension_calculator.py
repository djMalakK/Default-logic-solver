
from input_parser import parse_formula
from default_theory import DefaultTheory
from formula_representation import Not
from logical_evaluator import LogicalEvaluator



class ExtensionCalculator:

    def initialize_extension(self, theory):
        extension = theory.world.copy()
        return extension

    def is_prerequisite_satisfied(self, default, extension):
        evaluator = LogicalEvaluator()

        formulas = extension.copy()
        #We set the opposite of the prerequisite for example if I have Q I set it as not Q 
        #And if that is consistent it means that Q does not exist which leads to a result of "false" 
        formulas.append(Not(default.prerequisite))
        #means the prerequisite doesnt exsite 
        if evaluator.is_consistent(formulas):
            return False

        return True


