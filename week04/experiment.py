
class Experiment:
    """Represents an AI model experiment with validated accuracy."""

    def __init__(self, experiment_id, model_name, dataset_name, accuracy):
        # Validate that accuracy is a numeric value between 0 and 1
        if not (0.0 <= accuracy <= 1.0):
            raise ValueError(f"Accuracy {accuracy} is invalid. Must be between 0 and 1.")

        self.experiment_id = str(experiment_id)
        self.model_name = str(model_name)
        self.dataset_name = str(dataset_name)
        self.accuracy = float(accuracy)

    def to_dictionary(self):
        """Convert experiment instance to a JSON-compatible dictionary."""
        return {
            "experiment_id": self.experiment_id,
            "model_name": self.model_name,
            "dataset_name": self.dataset_name,
            "accuracy": self.accuracy,
        }
