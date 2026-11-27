
from .input_parser import parse_formula
from .default_theory import DefaultTheory
from .formula_representation import Not
from .logical_evaluator import LogicalEvaluator
from itertools import combinations



class ExtensionCalculator:

    def initialize_extension(self, theory):
        extension = theory.world.copy()
        return extension

    def is_prerequisite_satisfied(self, default, extension):
        evaluator = LogicalEvaluator()

        formulas = extension.copy()
        #We set the opposite of the prerequisite for example if I have Q I set it as not Q 
        # And if that is consistent it means that Q does not exist which leads to a result of "false" 
        formulas.append(Not(default.prerequisite))
        #means the prerequisite doesnt exsite 
        if evaluator.is_consistent(formulas):
            return False

        return True

    def are_justifications_consistent(self, default, extension):
        evaluator = LogicalEvaluator()

        for justification in default.justifications:

          formulas = extension.copy()
          formulas.append(justification)

          # if the set is inconsistent it means that adding this justification
          # creates a contradiction with the current extension
          # so it means the justification isn't acceptable
          if not evaluator.is_consistent(formulas):
            return False

        return True

    def is_default_applicable(self, default, extension):

       if not self.is_prerequisite_satisfied(default, extension):
           return False

       if not self.are_justifications_consistent(default, extension):
          return False

       return True

    def apply_default(self, default, extension):
       if self.is_default_applicable(default, extension):

          if default.conclusion not in extension:
            extension.append(default.conclusion)

            return True

       return False

    def calculate_extension(self, theory):

      # Initialize the extension with the initial world
      extension = self.initialize_extension(theory)

      changed = True
   
       # Continue applying defaults while the extension changes
      while changed:

        changed = False

        # Examine each default in the theory
        for default in theory.defaults:

            # Try to apply the default
            if self.apply_default(default, extension):

                # A new conclusion has been added
                changed = True

      return extension

    def generate_combinations(self, defaults):
     all_combinations = []
      # +1 here we consider the 0 defaut when we have no default
     for i in range(len(defaults) + 1):
        current_combinations = combinations(defaults, i) 

        for combination in current_combinations:
            all_combinations.append(combination)

     return all_combinations

    
    def compute_gamma(self, theory, candidate):

     current = theory.world.copy()

     changed = True

     while changed:
        changed = False

        for default in theory.defaults:

            if self.is_prerequisite_satisfied(default, current):

                if self.are_justifications_consistent(default, candidate):

                    if default.conclusion not in current:
                        current.append(default.conclusion)
                        changed = True

     return current

    
    def are_equivalent(self, first, second):

     evaluator = LogicalEvaluator()

     for formula in first:
        formulas = second.copy()

        formulas.append(Not(formula))
         #  if it is consistent means second doesnt have the same formula 
        if evaluator.is_consistent(formulas):
            return False

     for formula in second:
        formulas = first.copy()
        formulas.append(Not(formula))

        if evaluator.is_consistent(formulas):
            return False

     return True



    def build_candidate(self, theory, combination):
     candidate = theory.world.copy()
       # on parcours que les defauts selectionnees dans notre combinaison
     for default in combination:
        # on ajoute leurs conclusion
        candidate.append(default.conclusion)
        # it can be not valid here we are going just to test 

     return candidate

    def is_valid_candidate(self, theory, candidate, combination):
     #check every default in the theory
     for default in theory.defaults:
         # check if the default can be applied to the candidate
        is_applicable = self.is_default_applicable(default, candidate)
         # check if the default was selected in the current combination
        is_selected = default in combination
          #the candidate is invalid if the two results are different
        if is_applicable != is_selected:
            return False

       # if all selected defaults match the applicable defaul the candidate is valid
     return True

    
    
    def calculate_all_extensions(self, theory):

     extensions = []

     evaluator = LogicalEvaluator()

     if not evaluator.is_consistent(theory.world):
        return extensions

     all_combinations = self.generate_combinations(theory.defaults)

     for combination in all_combinations:

        
        candidate = self.build_candidate(theory, combination) 
        if not evaluator.is_consistent(candidate):
            continue

        
        gamma = self.compute_gamma(theory, candidate)

       
        if not evaluator.is_consistent(gamma):
            continue

      
        if self.are_equivalent(candidate, gamma):
            extensions.append(candidate)

     return extensions

