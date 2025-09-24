from enum import Enum

class Category(Enum):
    ONE_TAP = "One Tap"
    BURST = "Burst"
    RAMP_UP = "Ramp Up"

    UNKNOWN = "Unknown"

class Rune:
    name: str
    category: Category
    all_in_health_min: float
    all_in_health_max: float

    def __init__(self, name: str, category: Category, all_in_health_min: float = 0.0, all_in_health_max: float = 0.0):
        self.name = name
        self.category = category
        self.all_in_health_min = all_in_health_min
        self.all_in_health_max = all_in_health_max

rune_list: list[Rune] = [
    Rune("Fleet Footwork", Category.ONE_TAP, 0.0, 0.3),
    Rune("Arcane Comet", Category.ONE_TAP, 0.0, 0.3),
    Rune("First Strike", Category.ONE_TAP, 0.0, 0.3),

    Rune("Hail of Blades", Category.BURST, 0.3, 0.5),
    Rune("Electrocute", Category.BURST, 0.3, 0.7),
    Rune("Dark Harvest", Category.BURST, 0.3, 0.5),
    Rune("Press the Attack", Category.BURST, 0.3, 0.7),

    Rune("Conqueror", Category.RAMP_UP, 0.7, 1.0),
    Rune("Lethal Tempo", Category.RAMP_UP, 0.7, 1.0),

    Rune("SKIP", Category.UNKNOWN, 0, 0),
]

category_score: dict[Category, float] = {
    Category.UNKNOWN: 0.0,
    Category.ONE_TAP: 0.25,
    Category.BURST: 0.50,
    Category.RAMP_UP: 0.75,
}

def print_rune_options():
    for idx, rune in enumerate(rune_list):
        print(f"{idx + 1}. {rune.name} ({rune.category.value})")

def get_rune_selection() -> tuple[Rune, Rune]:
    print("Rune Selection:")

    print_rune_options()

    adc_idx = int(input("Enter the number of the ADC keystone: ")) - 1
    adc_rune = rune_list[adc_idx]
    
    support_idx = int(input("Enter the number of the Support keystone: ")) - 1
    support_rune = rune_list[support_idx]

    return adc_rune, support_rune

def main():
    adc1_rune, support1_rune = get_rune_selection()
    adc2_rune, support2_rune = get_rune_selection()

    score1 = (category_score[adc1_rune.category] + category_score[support1_rune.category]) / 2
    score2 = (category_score[adc2_rune.category] + category_score[support2_rune.category]) / 2

    print(f"\nTeam 1 Score: {score1:.2f} -- ({adc1_rune.name}, {support1_rune.name})")
    print(f"Team 2 Score: {score2:.2f} -- ({adc2_rune.name}, {support2_rune.name})")

    longer_team = 1 if score1 > score2 else 2
    shorter_team = 1 if score1 < score2 else 2
    print(f"\nTeam {longer_team} should take LONG trades\n\t- All-in enemy health range: {adc1_rune.all_in_health_min*100 if longer_team == 1 else adc2_rune.all_in_health_min*100}% to {adc1_rune.all_in_health_max*100 if longer_team == 1 else adc2_rune.all_in_health_max*100}%")
    print(f"Team {shorter_team} should take SHORT trades\n\t- All-in enemy health range: {adc1_rune.all_in_health_min*100 if shorter_team == 1 else adc2_rune.all_in_health_min*100}% to {adc1_rune.all_in_health_max*100 if shorter_team == 1 else adc2_rune.all_in_health_max*100}%")



if __name__ == "__main__":
    main()
