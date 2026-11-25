from core.input_parser import parse_formula


#Tests 
formula = parse_formula("~(P & Q)")
print(formula)
print("hello")


print(parse_formula("P"))
print(parse_formula("~P"))
print(parse_formula("P & Q"))
print(parse_formula("P | Q"))
print(parse_formula("P -> Q"))
print(parse_formula("P <-> Q"))
print(parse_formula("Parent(x, karim)"))
print(parse_formula("~P & Q | R -> S"))