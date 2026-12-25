# Node-RED Challenge #2

## Create a simple flow that

1. Generates random values, every second ranging from 2.0 to 6.0 (single decimal point). As the values will be plotted, to receive a smooth graph and realistic step up/down, after the first random number, every other number (from the 2nd second onwards) should be +/- 10% of the value generated in the previous second.
Example:

    - Time: 1s, Number: 4.3
    - Time: 2s, Number: 4.6
    - Time: 3s, Number: 4.5
 ...

2. Saves the last 60 records and calculates min, max, and mean values. Displays them in a dashboard (for example using a template node).
3. Plots values in a trend (last 60 sec), updating with every new record

> Hint: Use the Math function for calculations and utilise environment variables (context/flow/global) for value storage.

### 💡 You’ll learn

- How to work with timestamps in Node-RED
- How to use Function nodes and Math library for calculations
- How to work with environment variables
- How to format and display data using dashboard pallette

### 🧩 Nodes used

- Inject – to generate the timestamp and act as a trigger
- Function – to convert it
- Debug – to display the result
- dashboard v1/v2 for ui display

### 🎯 Goal

Every second a new value is generated according to specification and added to the records. All values are displayed in node-red's UI dashboard and plotted in a graph and continue to do so, with a limit of last 60 seconds (60 records).
