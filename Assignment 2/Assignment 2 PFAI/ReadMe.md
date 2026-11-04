# Patient Dataset Audit Toolkit
## Assignment 2 — Python and Pandas

## 1. Overview

The Patient Dataset Audit Toolkit is a Python project developed to examine and improve the quality of a synthetic patient dataset. It uses a reusable class named `PatientDataset` and the Pandas library to perform data validation, auditing, and cleaning.

The toolkit checks for incomplete records, duplicate entries, repeated patient identifiers, incorrect numeric values, nonnumeric data, and inconsistent department names. After processing the input, it produces a cleaned dataset and an audit report in JSON format.

The project is intended for educational purposes and demonstrates data preprocessing techniques. It is not designed to provide medical advice, diagnoses, or clinical decisions.

## 2. Project Structure

The project is organized into the following files and directories:

| File or directory | Purpose |
|---|---|
| `patient_dataset.py` | Implements the `PatientDataset` class and its data-processing methods. |
| `demo.py` | Demonstrates the toolkit and generates the output files. |
| `test_patient_dataset.py` | Checks program behavior using Python assertions. |
| `data/patients_messy.csv` | Original dataset supplied for the assignment, containing 100 records. |
| `data/personal_cases.csv` | Additional synthetic data used for individual test cases. |
| `output/audit.json` | Stores information about the dataset's quality issues. |
| `output/patients_clean.csv` | Stores the processed patient records. |
| `README.md` | Explains the project, validation rules, and usage. |
| `AI_USE.md` | Describes how AI assistance was used during development. |

The supplied dataset is kept separate from the generated output so that the original records remain available for comparison.

## 3. Required Data and Validation

The input CSV must contain these four fields:

- `patient_id`
- `age`
- `heart_rate`
- `department`

The program validates the data according to the following conditions:

- Every patient must have a valid, nonempty identifier.
- Patient identifiers must be unique after exact duplicate records have been removed.
- Age values must fall within the inclusive range of 0 to 120.
- Heart-rate values must fall within the inclusive range of 30 to 220.
- Values that cannot be interpreted as numbers are treated as missing during numeric processing.

These numeric limits are requirements of the assignment and should not be interpreted as medical guidance.

## 4. Data Processing Workflow

The cleaning process is divided into a series of steps to make the results easier to inspect and verify.

1. **Read the input:** Load the CSV file and interpret empty strings, `missing`, `N/A`, and `-` as missing-value markers.
2. **Validate the structure:** Confirm that all required columns are available before continuing.
3. **Protect the source data:** Create a deep copy of the original DataFrame for subsequent cleaning.
4. **Remove identical records:** Identify and remove exact duplicate rows, then reset the DataFrame index.
5. **Validate patient identifiers:** Remove surrounding whitespace and check for missing, empty, or repeated IDs.
6. **Normalize department names:** Convert department labels to uppercase, remove surrounding spaces, and apply the defined mappings.
7. **Handle missing departments:** Replace missing or empty department labels with `Unknown`.
8. **Convert numeric columns:** Convert age and heart-rate entries to numeric values, treating unconvertible entries as missing.
9. **Check permitted ranges:** Replace age and heart-rate values outside their specified ranges with missing values.
10. **Track missing-value replacement:** Create Boolean flags indicating which numeric values require imputation.
11. **Fill missing values:** Calculate the median from valid values in each numeric column and use it to fill missing entries.
12. **Return the result:** Provide the cleaned DataFrame while preserving the original DataFrame for auditing.

This order ensures that invalid values are excluded from the median calculation and that the original data can be examined independently of the cleaned results.

## 5. Department Name Mapping

Department labels may refer to the same department but use different abbreviations or formatting. The toolkit standardizes the following labels:

| Input label | Normalized label |
|---|---|
| `GEN MED` | `GENERAL MEDICINE` |
| `GENERAL MED` | `GENERAL MEDICINE` |
| `GENERAL-MED` | `GENERAL MEDICINE` |
| `CARDIO` | `CARDIOLOGY` |
| `NEUROLOGY` | `NEUROLOGY` |
| `ORTHOPEDICS` | `ORTHOPEDICS` |

Before mapping, the program removes surrounding spaces and converts labels to uppercase. Missing or empty department values are assigned `Unknown`.

## 6. Executing the Project

Run the following commands from the repository root in the configured course environment.

**Start the demonstration:**

```bash
uv run python Assignment_02/demo.py
```

**Execute the test suite:**

```bash
uv run python Assignment_02/test_patient_dataset.py
```

When the included assertions succeed, the test script should print:

```text
All tests passed.
```

If a file cannot be found, check the working directory, the spelling of the CSV filename, and the relative path used by the program.

## 7. Expected Audit and Cleaning Results

According to the assignment specifications, processing `patients_messy.csv` should produce the following results:

| Measurement | Expected value |
|---|---:|
| Number of original rows | 100 |
| Number of original columns | 4 |
| Exact duplicate rows detected | 1 |
| Repeated ID occurrences after deduplication | 0 |
| Invalid age values | 4 |
| Invalid heart-rate values | 2 |
| Nonnumeric age entries | 1 |
| Nonnumeric heart-rate entries | 1 |
| Rows remaining after cleaning | 99 |
| Median used for age imputation | 52 |
| Median used for heart-rate imputation | 80.5 |
| Number of `True` values in `age_imputed` | 11 |
| Number of `True` values in `heart_rate_imputed` | 9 |

**Verification status:** The test script displayed `All tests passed.` and the demonstration program was run. However, successful test execution alone does not establish that every output value matches the specification. The generated JSON and cleaned CSV files should be inspected to confirm the figures above.

## 8. Additional Tests Using Personal Data

The file `data/personal_cases.csv` is intended for testing scenarios beyond the supplied dataset. These additional records help examine how the program handles boundary values, missing information, invalid numbers, and inconsistent department labels.

The following table records the expected behavior before the additional tests are completed.

| Test scenario | Expected behavior | Result |
|---|---|---|
| Numeric values outside the permitted ranges | Invalid entries become missing before imputation. | To be verified |
| Missing numeric values | Missing entries are replaced with the median of valid values in the corresponding column. | To be verified |
| Department abbreviation | `GEN MED` is converted to `GENERAL MEDICINE`. | To be verified |

Before execution, the expected medians should be calculated from the valid numeric values in the personal dataset. After running the program, the actual results should be recorded and compared with those predictions.

Any difference between a prediction and the observed output should be documented and investigated rather than silently changing the recorded prediction.

## 9. Key Implementation Decisions

### 9.1 Keeping the original dataset unchanged

The cleaning method starts by creating a deep copy of the DataFrame. This allows the program to modify the copied data without unintentionally changing the original records stored in `self.raw`.

Keeping the source data intact makes it possible to audit the initial dataset and compare it with the cleaned version.

### 9.2 Deduplicating before validating patient IDs

Exact duplicate rows contain identical values across all columns. Removing these records first prevents identical copies from being treated as separate conflicting records.

After exact duplicates are removed, any remaining repeated patient ID indicates that the identifier appears in multiple distinct records. The program raises an error so that the conflict can be investigated instead of being silently discarded.

### 9.3 Converting invalid text into missing values

Pandas supports numeric conversion with `errors="coerce"`. When an entry cannot be converted into a number, this option represents it as a missing value rather than stopping the conversion with an exception.

This makes it possible to identify and process nonnumeric entries consistently with other missing data.

### 9.4 Validating numbers before calculating medians

Values outside the allowed age or heart-rate ranges are not suitable for the assignment's imputation calculation. The program replaces these values with missing values before computing the median.

As a result, the median is calculated using the remaining valid numeric observations rather than including invalid entries that could distort the result.

### 9.5 Recording imputed values

The `age_imputed` and `heart_rate_imputed` columns are Boolean indicators. A `True` value identifies a record whose corresponding numeric field required replacement because the original value was missing, nonnumeric, or outside the permitted range.

These indicators make it easier to distinguish observed values from values supplied by the cleaning process.

## 10. Limitations

The toolkit has several limitations:

1. **Fixed department mappings:** Only the department variations included in the mapping rules are standardized automatically. Other variations may require additional entries.
2. **Median imputation:** Filling missing values with medians simplifies the dataset but may reduce its natural variation and does not recover the original values.
3. **Conflicting identifiers:** The program can identify repeated patient IDs but cannot determine which distinct record is correct without additional information.
4. **Fixed validation ranges:** The numeric limits are defined for this programming assignment and are not intended to evaluate a person's health.
5. **Synthetic data:** The dataset is intended for software testing and does not establish the reliability of the program for real-world clinical use.

## 11. Final Summary

This project applies fundamental Python and Pandas concepts to a practical data-quality problem. It demonstrates class-based programming, CSV handling, data validation, exception handling, duplicate detection, numeric conversion, department normalization, median imputation, JSON reporting, and assertion-based testing.

The main objective is to produce a cleaned dataset while retaining the original records and documenting the issues identified during processing. The final outputs should be compared with the assignment's expected results before the project is submitted.