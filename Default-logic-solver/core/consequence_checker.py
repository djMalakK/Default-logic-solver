
from .formula_representation import Not
from .logical_evaluator import LogicalEvaluator


class ConsequenceChecker:

    def __init__(self):
        self.evaluator = LogicalEvaluator()

    #check whether a formula is logically implied by an extension
    def is_logically_implied(self, formula, extension):

        formulas = extension.copy()
        #we put the not formula if we have contradiction that means it is not logical implied 
        formulas.append(Not(formula))


        return not self.evaluator.is_consistent(formulas)


   
    def is_credulous(self, formula, extensions):

        #at least one extension must entail the formula
        for extension in extensions:

            if self.is_logically_implied(formula, extension):
                return True

        return False

    def is_skeptical(self, formula, extensions):

        # every extension must entail the formula
        for extension in extensions:

            if not self.is_logically_implied(formula, extension):
                return False

        return True
