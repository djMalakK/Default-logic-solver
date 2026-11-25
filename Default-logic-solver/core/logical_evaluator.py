
from itertools import product

from .formula_representation import (
    Atom, Not, And, Or, Implies, Iff
)

from .input_parser import(
    parse_formula
)



class LogicalEvaluator:


    #get all atoms used in a formula
    # Recursively traverse the formula tree to collect all unique atom if
    #  the formula is an Atom add it to the list if it isnt already there
    # if it is a "Not" explore the formula inside it
    #otherwise explore both the left and right parts of the formula 
    def get_atoms(self, formula, atoms):

        if isinstance(formula, Atom):
            name = str(formula)
            #to avoid repetition 
            if name not in atoms:
                atoms.append(name)

        elif isinstance(formula, Not):
            self.get_atoms(formula.formula, atoms)

        else:
            self.get_atoms(formula.left, atoms)
            self.get_atoms(formula.right, atoms)




    #Evaluate a formula recursively using a given interpretation ex  { p:true q:false }
    #each atom is evaluated using its truth value from the interpretation dictionary 
    # For compound formula recursively evaluate their subformulas
    #  and combine their truth values according to the logical operator.
    def evaluate(self, formula, interpretation):

        
        if isinstance(formula, Atom): 
            # on retire la valeur de verite de formula par example si formula = p alors interpretation["p"]
            #renvoie true 
            return interpretation[str(formula)]

        if isinstance(formula, Not):
            return not self.evaluate(formula.formula, interpretation)

          
        if isinstance(formula, And):
            left = self.evaluate(formula.left, interpretation)
            right = self.evaluate(formula.right, interpretation)
            return left and right

        if isinstance(formula, Or):
            left = self.evaluate(formula.left, interpretation)
            right = self.evaluate(formula.right, interpretation)
            return left or right

        if isinstance(formula, Implies):
            left = self.evaluate(formula.left, interpretation)
            right = self.evaluate(formula.right, interpretation)
            return not left or right

        if isinstance(formula, Iff):
            left = self.evaluate(formula.left, interpretation)
            right = self.evaluate(formula.right, interpretation)
            return left == right

        raise ValueError("Unknown formula type")




    #check if a set of formulas is consistent
    #we should find at least one interpretation true so we can say it is consistent
    def is_consistent(self, formulas):

        atoms = []

        #Collect all atoms from the formulas
        for formula in formulas:
            self.get_atoms(formula, atoms)

        #Generate all possible interpretations
        interpretations = product([False, True], repeat=len(atoms))

        #Test every interpretation
        for values in interpretations:

            interpretation = {}

            for i in range(len(atoms)):
                interpretation[atoms[i]] = values[i]

            all_true = True

            for formula in formulas:
                if not self.evaluate(formula, interpretation):
                    all_true = False
                    break

            if all_true:
                return True
        # finished the loop without all_true=True so there's no interpretation thats make our set true 
        return False


#test
evaluator = LogicalEvaluator()

world = [
        parse_formula("P"),
        parse_formula("P -> Q"),
        parse_formula("~Q")
    ]

result = evaluator.is_consistent(world)
print("Is W consistent?", result)
