import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

def plot_probabilities(x, y_dict, title="Probability Graph", xlabel="Value", ylabel="Probability"):
    """
    Plot multiple probability lines.
    y_dict should be a dict: { 'label': y_values, ... }
    """
    plt.figure(figsize=(8, 5))

    for label, y in y_dict.items():
        plt.plot(x, y, label=label)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()
