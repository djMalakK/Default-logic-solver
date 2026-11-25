import json
import os 

from .default_theory import Default, DefaultTheory
from .input_parser import parse_formula

class TheoryFileManager:

    def save_theory(self, theory, filename):

        os.makedirs("data", exist_ok=True)
        filename = os.path.join("data", filename)

        data = {
            "world": [str(formula) for formula in theory.world],
            "defaults": []
        }

        for default in theory.defaults:
            data["defaults"].append({
                "prerequisite": str(default.prerequisite),
                "justifications": [str(j) for j in default.justifications],
                "conclusion": str(default.conclusion)
            })

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_theory(self, filename):

        filename = os.path.join("data", filename)

        with open(filename, "r") as file:
            data = json.load(file)

        world = []

        for formula in data["world"]:
            world.append(parse_formula(formula))

        defaults = []

        for item in data["defaults"]:
            prerequisite = parse_formula(item["prerequisite"])

            justifications = []
            for j in item["justifications"]:
                justifications.append(parse_formula(j))

            conclusion = parse_formula(item["conclusion"])

            default = Default(prerequisite, justifications, conclusion)
            defaults.append(default)

        return DefaultTheory(world, defaults)