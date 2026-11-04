# AI Assistance Report — Assignment 2

## 1. Purpose of Using AI

ChatGPT was used during the development of Assignment 2 as a support tool for understanding the task, working with Python and Pandas, creating test data, solving technical issues, and organizing the project documentation.

The suggestions provided by AI were reviewed during development, and the program was executed to examine its behavior. The final implementation and its results should be understood and verified by me before submission.

## 2. AI Interaction History

### A. Understanding the Project Requirements

**Prompt used:** Help me understand Assignment 2 and explain how to implement a patient dataset management class using basic Python and Pandas.

**Outcome:** ChatGPT explained the main responsibilities of the class, including importing patient records, checking the dataset structure, detecting data quality problems, handling invalid values, correcting department names, filling missing numeric data, tracking imputed values, and producing an audit report in JSON format.

### B. Creating Data for Testing

**Prompt used:** The provided CSV files are empty. Help me prepare suitable synthetic records based on the assignment instructions so I can develop and test my program.

**Outcome:** ChatGPT assisted with preparing a larger synthetic dataset based on the assignment's sample records and data quality requirements. The records were designed to help test different situations, such as missing information, repeated records, invalid numeric entries, text in numeric fields, and variations in department names.

The dataset served as test input for the cleaning program. The original files supplied for the assignment were retained separately.

### C. Resolving an Input File Error

**Prompt used:** My Python test script cannot locate the patient CSV file. Help me investigate the FileNotFoundError.

**Outcome:** ChatGPT suggested inspecting the working directory and listing the contents of the data folder. This helped identify that the filename used in the program did not match the actual filename. The path was corrected, and the test script was executed again, displaying the message `All tests passed`.

### D. Organizing the Documentation

**Prompt used:** Help me document the implementation, testing process, and use of AI for Assignment 2.

**Outcome:** ChatGPT helped arrange the project information into readable documentation. This included explaining the purpose of the program, describing the cleaning process, documenting the project files, and listing important checks to perform before submission.

## 3. Problem-Solving Example

One issue encountered during development was the inability of the test script to open its input CSV file.

Rather than modifying the cleaning algorithm, I investigated the file location and checked the names of the files available in the data directory. The investigation revealed a spelling difference between the filename expected by the code and the filename present in the folder.

After correcting the file path, I ran the test script again. It displayed `All tests passed`. This experience demonstrated the importance of checking file locations and names before investigating problems in the program's main logic.

## 4. Development and Testing Activities

The following activities were included in the development and verification process:

1. Executed the test script to check the implemented functionality.
2. Ran the demonstration script to examine the program in use.
3. Investigated the CSV file location and resolved the filename mismatch.
4. Reviewed the assignment requirements concerning row counts, duplicate records, missing data, and invalid numeric values.
5. Examined the expected behavior of department-name standardization and median-based imputation.
6. Reviewed the use of imputation flags to identify values filled during cleaning.
7. Checked the requirement to preserve the original dataset when performing auditing and cleaning operations.
8. Examined the expected generation of the cleaned CSV file and JSON audit report.

The test script reported that all tests passed after the file path was corrected. However, the generated files and their contents must also be inspected to confirm that the final results satisfy every assignment requirement.

## 5. Knowledge and Skills Developed

Working on this assignment provided an opportunity to practice the following concepts:

- Defining Python classes and implementing their methods.
- Reading and processing CSV files with Pandas.
- Checking dataset columns and validating input data.
- Finding missing entries and duplicate records.
- Detecting invalid numeric values and unexpected text entries.
- Cleaning and standardizing categorical data.
- Calculating medians to replace missing numeric values.
- Recording imputed values using Boolean indicators.
- Creating independent copies of DataFrames to protect original data.
- Exporting structured audit information to JSON.
- Testing program behavior with Python assertions.
- Diagnosing file path and filename errors.

## 6. Academic Integrity and AI Transparency

ChatGPT supported the learning and development process by providing explanations, coding guidance, testing suggestions, and documentation assistance.

AI-generated suggestions were treated as assistance rather than proof that the implementation was correct. Running the code, examining the output, and checking the assignment requirements remain important parts of the verification process.

I am responsible for understanding the submitted implementation and being able to explain the data validation process, cleaning decisions, testing approach, and purpose of each generated file during the assignment demonstration.

This report describes the intended development and verification process. Any statements about testing or results should be retained only when they accurately reflect the work completed.