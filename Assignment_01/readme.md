# Student Support Rule Engine

## Program Description

Student Support Rule Engine is a Python command-line program that collects
attendance, assignment average, and missed submissions. It validates the
input and classifies the student into a support-priority category.

## Support Rules

1. High priority:
   - Attendance is below 60 OR missed submissions are 4 or more.

2. Moderate priority:
   - Attendance is below 75 OR assignment average is below 60 OR
     missed submissions are 2 or more.

3. Routine monitoring:
   - None of the previous conditions are true.

## Files

### support_engine.py
Contains the input validation functions, support classification,
advisory message function, and main program.

### test_support_engine.py
Contains assertion tests for the classification and advisory messages.

### README.md
Contains information about the assignment, rules, files, commands,
and limitations.

## Run the Program

```text
uv run python Assignment_01/support_engine.py