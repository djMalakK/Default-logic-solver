
from formula_representation import Atom, Constant, Variable



#one default rule (D:d1)
class Default:

    def __init__(self, prerequisite, justifications, conclusion):
        self.prerequisite = prerequisite
        self.justifications = justifications
        self.conclusion = conclusion

    
    def __str__(self):
        justifications = []

        for item in self.justifications:
            justifications.append(str(item))

        justifications = ", ".join(justifications)

        return f"{self.prerequisite} : {justifications} / {self.conclusion}"



#complete default theory (W, D)
class DefaultTheory:

    def __init__(self, world, defaults):
        self.world = world
        self.defaults = defaults

   
    def __str__(self):
        world = []
        defaults = []

        for formula in self.world:
            world.append(str(formula))

        for default in self.defaults:
            defaults.append(str(default))

        world = ", ".join(world)
        defaults = ", ".join(defaults)

        return f"W = [{world}]\nD = [{defaults}]"


#Test 

bird = Atom("Bird", [Constant("tweety")])
fly = Atom("Fly", [Variable("x")])

default = Default(bird, [fly], fly)

theory = DefaultTheory([bird], [default])

print(theory)
