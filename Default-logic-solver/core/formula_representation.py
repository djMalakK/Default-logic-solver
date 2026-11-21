
class Term:
    pass


class Formula:
    pass


class Variable(Term):
    # x, y, z
    def __init__(self, name):
        self.name = name


class Constant(Term):
    # lina , malak ..
    def __init__(self, name):
        self.name = name


class Atom(Formula):
    # Parent(x, ali) or P
    def __init__(self, predicate, arguments):
        self.predicate = predicate
        self.arguments = arguments
    def __str__(self):
      if not self.arguments:
          return self.predicate

      args = ", ".join(str(arg.name) for arg in self.arguments)
      return f"{self.predicate}({args})"


class Not(Formula):
    def __init__(self, formula):
        self.formula = formula
    def __str__(self):
        return f"~{self.formula}"


class And(Formula):
    def __init__(self, left, right):
        self.left = left
        self.right = right
    def __str__(self):
         return f"({self.left} & {self.right})"


class Or(Formula):
    
    def __init__(self, left, right):
        self.left = left
        self.right = right
    def __str__(self):
        return f"({self.left} | {self.right})"


class Implies(Formula):
    
    def __init__(self, left, right):
        self.left = left
        self.right = right
    def __str__(self):
        return f"({self.left} -> {self.right})"


class Iff(Formula):
    
    def __init__(self, left, right):
        self.left = left
        self.right = right
    def __str__(self):
        return f"({self.left} <-> {self.right})"









