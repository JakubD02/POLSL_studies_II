class Rule:
    def __init__(self, conditions, conclusion, certainty=1.0):
        self.conditions: set = conditions      # lista faktów wymaganych do aktywacji reguły
        self.conclusion = conclusion      # fakt, który zostaje dodany po aktywacji
        self.certainty = certainty        # współczynnik pewności reguły

class ExpertSystem:
    def __init__(self, rules):
        self.rules = rules
        self.facts: set = set()
        self.certainty_factors = {}
        self.derived_by = {}

    def add_fact(self, fact, certainty=1.0):
        self.facts.add(fact)
        self.certainty_factors[fact] = certainty

    def calculate_certainty(self, conditions, certainty) -> float:
        min_certainty_condition = min(self.certainty_factors.get(c, 0) for c in conditions)
        return min_certainty_condition * certainty

    def forward_chain(self):
        changed = True
        while changed:
            changed = False
            for rule in self.rules:
                if (rule.conditions & self.facts) == rule.conditions and rule.conclusion not in self.facts:
                    new_certainty = self.calculate_certainty(rule.conditions, rule.certainty)
                    self.add_fact(rule.conclusion, new_certainty)
                    self.derived_by[rule.conclusion] = rule
                    changed = True
        return self.facts

    def explain(self, fact, depth=0):
        indent = "  " * depth

        if fact not in self.facts:
            print("Brak wniosku.")
            return
        
        rule = self.derived_by.get(fact)
        cf = self.certainty_factors.get(fact)
        if rule is None:
            print(f"{indent}{fact} (CF = {cf:.3f}): fakt wejsciowy.")
            return
        
        print(f"{indent}{fact} (CF = {cf:.3f}) <- reguła: {rule.conditions}, CF reguły = {rule.certainty}")
        for c in rule.conditions:
            self.explain(c, depth + 1)

rules = [
    Rule(conditions={"gorączka", "kaszel"}, conclusion="infekcja_drog_oddechowych", certainty=0.9), # 0.81
    Rule(conditions={"infekcja_drog_oddechowych", "bol_miesni"}, conclusion="podejrzenie_grypy", certainty=0.8), # 0.64
    Rule(conditions={"infekcja_drog_oddechowych", "katar"}, conclusion="podejrzenie_przeziebienia", certainty=0.7), # -
    Rule(conditions={"podejrzenie_grypy", "wysoka_gorączka"}, conclusion="zalecana_wizyta_lekarska", certainty=0.95), # 0.608
]

system = ExpertSystem(rules)
system.add_fact("gorączka", 1.0)
system.add_fact("kaszel", 0.9)
system.add_fact("bol_miesni", 0.8)
system.add_fact("wysoka_gorączka", 1.0)

wyniki = system.forward_chain()
print(wyniki)
system.explain("zalecana_wizyta_lekarska")
