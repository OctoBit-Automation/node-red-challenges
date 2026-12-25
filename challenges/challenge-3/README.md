# Node-RED Challenge #3

## Create a simple flow that

1. Use previous flow from Challenge #2 to generate a random number and deviation of it every second, together with an average value after 60 sec.

2. Once a minute (on full minute i.e. 12:37:00, 12:38:00) save the average value to a database (type of database, name, table, and columns I will leave up to you) - I've used **MariaDB** with **HeidiSQL** client.

3. With a press of a dashboard button ("generate chart") pull the last 5 minutes from the database and plot them in a bar chart.

> Hint: Read how to plot historical data in charts here (dasbhoard v1): [Node-RED-Dashboard Charts](https://github.com/node-red/node-red-dashboard/blob/master/Charts.md)

### 💡 You’ll learn

- How to work with SQL Databases and write simple queries for read/write
- How to set up MariaDB database and browse it with HeidiSQL client
- How to plot historical data using dashboard's bar chart

### 🧩 Nodes used

- Inject – to generate the timestamp and act as a trigger
- Template – to prepare SQL query
- mysql node for sending query to MariaDB
- dashboard v1/v2 for ui display

### 🎯 Goal

A ui dashboard with a single "generate chart" button and chart element, displaying last 5 entries (1 per minute) of avarage data from the database.
