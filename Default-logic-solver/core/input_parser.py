
from formula_representation import (
    Variable, Constant, Atom,
    Not, And, Or, Implies, Iff
)


class Parser:

    # Initialize the parser
    def __init__(self, text):
        self.text = text
        self.position = 0

    # Skip spaces
    def skip_spaces(self):
        while self.position < len(self.text):
            if self.text[self.position] == " ":
                self.position += 1
            else:
                break

    # Read a name
    def read_name(self):
        self.skip_spaces()

        start = self.position

        while self.position < len(self.text):
            character = self.text[self.position]

            if not character.isalnum() and character != "_":
                break

            self.position += 1

        if start == self.position:
            raise ValueError("Name expected")

        return self.text[start:self.position]

    # Read a variable or a constant
    def read_term(self):
        name = self.read_name()

        if name in ["x", "y", "z"]:
            return Variable(name)

        return Constant(name)

    # Read an atomic formula it could be P(args) or just P , Q ect
    def read_atom(self):
        predicate = self.read_name()
        arguments = []

        self.skip_spaces()

        #Check if the predicate has arguments
        if self.position < len(self.text):
            if self.text[self.position] == "(":
                self.position += 1
                self.skip_spaces()

                # Read the arguments
                if self.position < len(self.text):
                    if self.text[self.position] != ")":
                        arguments.append(self.read_term())

                        self.skip_spaces()

                        while self.position < len(self.text):
                            if self.text[self.position] != ",":
                                break

                            self.position += 1
                            arguments.append(self.read_term())
                            self.skip_spaces()

                #Check the closing parenthesis
                if self.position >= len(self.text):
                    raise ValueError("Missing closing parenthesis")

                if self.text[self.position] != ")":
                    raise ValueError("Expected closing parenthesis")

                self.position += 1

        return Atom(predicate, arguments)

    # Read negation or parentheses
    def read_not(self):
        self.skip_spaces()

        # Read negation
        if self.position < len(self.text):
            if self.text[self.position] == "~":
                self.position += 1
                formula = self.read_not()
                return Not(formula)

        # Read parentheses
        if self.position < len(self.text):
            if self.text[self.position] == "(":
                self.position += 1

                formula = self.read_iff()

                self.skip_spaces()

                if self.position >= len(self.text):
                    raise ValueError("Missing closing parenthesis")

                if self.text[self.position] != ")":
                    raise ValueError("Expected closing parenthesis")

                self.position += 1
                return formula

        # Read a simple proposition
        return self.read_atom()

    #Read AND
    def read_and(self):
        formula = self.read_not()

        while True:
            self.skip_spaces()

            if self.text[self.position:self.position + 1] != "&":
                break

            self.position += 1

            right = self.read_not()

            formula = And(formula, right)

        return formula

    #Read OR
    def read_or(self):
        formula = self.read_and()

        while True:
            self.skip_spaces()

            if self.text[self.position:self.position + 1] != "|":
                break

            self.position += 1

            right = self.read_and()

            formula = Or(formula, right)

        return formula

    # Read implication
    def read_implies(self):
        formula = self.read_or()

        self.skip_spaces()

        if self.text[self.position:self.position + 2] == "->":
            self.position += 2

            right = self.read_implies()

            return Implies(formula, right)

        return formula

    # equivalence
    def read_iff(self):
        formula = self.read_implies()

        self.skip_spaces()

        if self.text[self.position:self.position + 3] == "<->":
            self.position += 3

            right = self.read_iff()

            return Iff(formula, right)

        return formula

    # Start reading the complete formula
    def parse(self):
        formula = self.read_iff() # cest pour la priorite 

        self.skip_spaces()

        if self.position != len(self.text):
            raise ValueError("Invalid formula")

        return formula



def parse_formula(text):
    parser = Parser(text)
    return parser.parse()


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