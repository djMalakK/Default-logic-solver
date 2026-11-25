from .consequence_checker import ConsequenceChecker


class ExplanationGenerator:

    def __init__(self):
        self.checker = ConsequenceChecker()

    def explain(self, formula, extensions):
        for i, extension in enumerate(extensions, 1):
            if self.checker.is_logically_implied(formula, extension):
                print(f"{formula} is true in extension {i}.")
            else:
                print(f"{formula} is not true in extension {i}.")

        if self.checker.is_credulous(formula, extensions):
            print("\nIt is a credulous consequence.")
        else:
            print("\nIt is not a credulous consequence.")

        if self.checker.is_skeptical(formula, extensions):
            print("It is a skeptical consequence.")
        else:
            print("It is not a skeptical consequence.")