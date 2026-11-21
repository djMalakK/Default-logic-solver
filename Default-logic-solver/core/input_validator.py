from input_parser import parse_formula
from logical_evaluator import LogicalEvaluator



# Validate a logical formula 
def validate_formula(text):
    # if we can parse a formula than we return true 
    try:
        parse_formula(text)
        return True
    #else we return false 
    except ValueError:
        return False


def has_contradiction(justifications):

    evaluator = LogicalEvaluator()

    formulas = []

    for item in justifications:
        formulas.append(parse_formula(item))

    return not evaluator.is_consistent(formulas)


#validate a default rule
#The prerequisite (P) we verify that it is a valid logical formula
#The justifications Bi verify that each justification is a valid logical formula and that they are not contradictory to one another
#The conclusion verify that it is a valid logical formula
def validate_default(default_text):

    parts = default_text.split(":")

    if len(parts) != 2:
        return False

    prerequisite = parts[0].strip()

    remaining = parts[1].split("/")

    if len(remaining) != 2:
        return False

    justifications = remaining[0].split(",")
    conclusion = remaining[1].strip()

  
    justifications_list = []

    for item in justifications:
        justifications_list.append(item.strip())

    #Check that all parts are present
    if prerequisite == "" or conclusion == "":
        return False

    for item in justifications_list:
        if item == "":
            return False

    #Validate prerequisite and conclusion
    if not validate_formula(prerequisite):
        return False

    if not validate_formula(conclusion):
        return False

   
    for item in justifications_list:
        if not validate_formula(item):
            return False

    
    if has_contradiction(justifications_list):
        return False

    return True


# Test the validator

print(validate_default("P : Q, R / S"))
print(validate_default("P : Q, ~Q / S"))
print(validate_default("P : (Q & R), ~(Q & R) / S"))