import numpy as np
from probabilities.dice import *
from graphs.probability_plotter import plot_probabilities

def main():
    sides = 100
    x = np.arange(0, sides + 1)

    y_dict = {
        "d100": [prob_pass_skill_d100(threshold) for threshold in x],
        "2d100 disadvantage": [prob_pass_skill_disadvantage_2d100(threshold) for threshold in x],
        "3d10 disadvantage": [prob_pass_skill_disadvantage_3d10(threshold) for threshold in x],
        "2d100 advantage": [prob_pass_skill_advantage_2d100(threshold) for threshold in x],
        "3d10 advantage": [prob_pass_skill_advantage_3d10(threshold) for threshold in x],
        "d100 hard": [prob_pass_skill_hard(threshold) for threshold in x],
    }

    plot_probabilities(
        x,
        y_dict,
        title=f"Probability of Passing skill",
        xlabel="Skill",
        ylabel="Probability"
    )

if __name__ == "__main__":
    main()
