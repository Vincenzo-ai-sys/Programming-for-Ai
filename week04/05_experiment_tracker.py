"""AI Experiment Tracker CLI Application."""

import json
from pathlib import Path
from experiment import Experiment

# Setup relative paths
lab_folder = Path(__file__).resolve().parent
json_path = lab_folder / "data" / "experiments.json"
report_path = lab_folder / "reports" / "experiment_summary.txt"


def add_experiment(experiments, experiment_id, model_name, dataset_name, accuracy):
    """Convert accuracy, validate, instantiate, and append Experiment."""
    try:
        acc_float = float(accuracy)
    except (ValueError, TypeError):
        raise ValueError(f"Accuracy value '{accuracy}' is non-numeric.")

    experiment = Experiment(experiment_id, model_name, dataset_name, acc_float)
    experiments.append(experiment)
    return experiment


def display_experiments(experiments):
    """Display all experiments or notify if empty."""
    if not experiments:
        print("No experiments are available")
        return

    for exp in experiments:
        print(
            f"{exp.experiment_id} | {exp.model_name} | {exp.dataset_name} | Accuracy: {exp.accuracy}"
        )


def search_experiment(experiments, experiment_id):
    """Search for an experiment by ID and return it or None."""
    for exp in experiments:
        if exp.experiment_id == experiment_id:
            return exp
    return None


def find_best_experiment(experiments):
    """Return the experiment with greatest accuracy or None."""
    if not experiments:
        return None
    return max(experiments, key=lambda experiment: experiment.accuracy)


def save_experiments(experiments, file_path):
    """Save all experiment instances as dictionaries into JSON."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    records = [exp.to_dictionary() for exp in experiments]

    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)


def load_experiments(file_path):
    """Load JSON records and return list of Experiment objects."""
    path = Path(file_path)
    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return [
                Experiment(
                    item["experiment_id"],
                    item["model_name"],
                    item["dataset_name"],
                    item["accuracy"],
                )
                for item in data
            ]
    except json.JSONDecodeError:
        print("Warning: Malformed JSON detected. Starting with empty list.")
        return []


def write_summary(experiments, file_path):
    """Write experiment summary report to text file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    best = find_best_experiment(experiments)

    lines = ["=== AI Experiment Summary Report ===\n\n"]
    for exp in experiments:
        lines.append(
            f"ID: {exp.experiment_id} | Model: {exp.model_name} | Accuracy: {exp.accuracy}\n"
        )

    if best is not None:
        lines.append(
            f"\nBest Experiment: {best.model_name} ({best.experiment_id}) with Accuracy {best.accuracy}\n"
        )

    with path.open("w", encoding="utf-8") as file:
        file.writelines(lines)


def run_assertions():
    """Execute required validation and assertion checks."""
    test_suite = []

    # 1. Conversion of accuracy string to float
    test_exp = add_experiment(test_suite, "TEST-1", "TestModel", "TestDataset", "0.75")
    assert test_exp.accuracy == 0.75, "String to float conversion failed."

    # 2. Conversion of an Experiment object to dictionary
    d = test_exp.to_dictionary()
    assert d["experiment_id"] == "TEST-1" and d["accuracy"] == 0.75, (
        "to_dictionary conversion failed."
    )

    # 3. Successful search for an existing experiment ID
    assert search_experiment(test_suite, "TEST-1") is not None, (
        "Search existing experiment failed."
    )

    # 4. Search for unknown ID returning None
    assert search_experiment(test_suite, "DOES_NOT_EXIST") is None, (
        "Search non-existent experiment failed."
    )

    # 5. Selection of experiment with greatest accuracy
    add_experiment(test_suite, "TEST-2", "BetterModel", "TestDataset", 0.95)
    best = find_best_experiment(test_suite)
    assert best.experiment_id == "TEST-2", (
        "Selection of greatest accuracy experiment failed."
    )

    # Confirm that accuracy outside 0-1 raises ValueError
    try:
        add_experiment(test_suite, "FAIL", "InvalidModel", "Dataset", 1.5)
        assert False, "Failed to raise ValueError for accuracy > 1."
    except ValueError:
        pass  # Expected behavior


def main():
    """Execute the complete experiment tracking routine."""
    # 30. Run assertions
    run_assertions()

    # 31. Load existing experiments
    experiments = load_experiments(json_path)

    # 32. Display loaded count at startup
    print(f"Loaded {len(experiments)} records at startup.")

    # 33. If empty, add the 3 demonstration records
    if not experiments:
        print("Initializing demonstration records...")
        add_experiment(
            experiments,
            "EXP-001",
            "Logistic Regression",
            "Student Performance",
            0.84,
        )
        add_experiment(
            experiments, "EXP-002", "Decision Tree", "Student Performance", 0.88
        )
        add_experiment(experiments, "EXP-003", "kNN", "Student Performance", 0.91)

    # 34. Display all experiments
    print("\nTracked Experiments:")
    display_experiments(experiments)

    # 35. Search for EXP-002 and display
    print("\nSearching for EXP-002:")
    found = search_experiment(experiments, "EXP-002")
    if found is not None:
        print(found.to_dictionary())
    else:
        print("Experiment was not found.")

    # 36. Find and display the highest accuracy experiment
    best = find_best_experiment(experiments)
    if best is not None:
        print(f"\nHighest Accuracy Model: {best.model_name} ({best.accuracy})")

    # 37. Save experiments to JSON
    save_experiments(experiments, json_path)

    # 38. Write summary file
    write_summary(experiments, report_path)
    print("Saved JSON records and generated experiment_summary.txt.")

    # 39. Load experiments.json again into a new list
    reloaded_experiments = load_experiments(json_path)

    # 40. Display number of reloaded records
    print(f"Reloaded {len(reloaded_experiments)} records successfully.")

    # 41. Assert that reloaded count equals saved count
    assert len(reloaded_experiments) == len(experiments), "Reload count mismatch!"


if __name__ == "__main__":
    main()
