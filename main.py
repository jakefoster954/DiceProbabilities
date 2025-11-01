import numpy as np
from probabilities.dice import *
from graphs.probability_plotter import plot_probabilities

def main():
    sides = 100
    x = np.arange(0, sides + 1)

    # Precompute lists once for reuse
    y_d100 = [prob_pass_skill_d100(threshold) for threshold in x]
    y_2d100_dis = [prob_pass_skill_disadvantage_2d100(threshold) for threshold in x]
    y_3d10_dis = [prob_pass_skill_disadvantage_3d10(threshold) for threshold in x]
    y_2d100_adv = [prob_pass_skill_advantage_2d100(threshold) for threshold in x]
    y_3d10_adv = [prob_pass_skill_advantage_3d10(threshold) for threshold in x]
    y_d100_hard = [prob_pass_skill_hard(threshold) for threshold in x]

    # Create the dictionary
    y_dict = {
        "d100": y_d100,
        "2d100 disadvantage": y_2d100_dis,
        "3d10 disadvantage": y_3d10_dis,
        "2d100 advantage": y_2d100_adv,
        "3d10 advantage": y_3d10_adv,
        "d100 hard": y_d100_hard,
    }

    # Compute the difference between two of them
    diff_2d100_vs_3d10_dis = list(map(lambda a, b: (a - b) * 100, y_3d10_dis, y_2d100_dis))

    plot_probabilities(
        x,
        y_dict,
        title=f"Probability of Passing skill",
        xlabel="Skill",
        ylabel="Probability"
    )

    plot_probabilities(
        x,
        {
            'Difference between 2d100 and 3d10': diff_2d100_vs_3d10_dis
        },
        title=f"Difference between d100 setups",
        xlabel="Skill",
        ylabel="Difference in probability (%)",
    )

if __name__ == "__main__":
    main()
