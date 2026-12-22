# Python Weather Data Analysis

Analyze a CSV containing `date,temperature_c` and report count, mean, minimum, and maximum temperatures.

## Objective
Practice CSV parsing, numeric validation, and summary statistics without assuming a live weather source.

## Technologies Used
Python 3.10+ standard library (`csv`, `statistics`, `argparse`).

## Requirements
Python 3.10+; CSV input must contain `date` and `temperature_c` columns.

## Working Principle
Rows are parsed as finite numeric Celsius values. Invalid or missing values fail with a row number; the program does not silently drop records.

## Implementation
Analysis functions are in `src/weather.py`. `examples/sample.csv` is clearly synthetic sample data.

## Execution Instructions
`python src/weather.py examples/sample.csv`; run `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: data analysis software.

## Results and Output
Running the command summarizes the included example dataset; it is not a forecast or actual weather observation.

## Applications
Exploring time series from a user-provided weather export.

## Future Improvements
Add date parsing, plots, and optional APIs with explicit source attribution.
