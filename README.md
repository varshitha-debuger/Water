# Water

Water Distribution Fairness Analysis
1. Problem Statement
Water demand and supply may differ across residential areas and from day to
day. This program analyses area-wise water demand and actual supply over
several days, calculates shortages and fulfilment percentages, compares
distribution levels, and identifies the most underserved areas.

2. Objectives
Store water demand and supply for multiple areas over several days.
Validate the supplied daily data.
Calculate daily and total water shortages.
Calculate the percentage of demand fulfilled in each area.
Compare distribution levels across areas.
Rank areas from most underserved to least underserved.
3. Assumptions
All quantities are measured in litres.
Every area has one demand value and one supply value for each day.
Demand and supply lists for an area have the same number of entries.
All areas are analysed over the same number of days.
Demand and supply values must be non-negative numbers.
Supply must not exceed demand in this dataset. If it does, the input is
flagged for correction rather than treating the excess as negative shortage.
An area with zero total demand is assigned 100% fulfilment.
The most underserved area is the one with the highest total shortage.
4. Formulas
Daily shortage

Daily Shortage = Daily Demand - Daily Supply
Total shortage

Total Shortage = Total Demand - Total Supply
Demand fulfilment percentage

Fulfilment Percentage = (Total Supply / Total Demand) * 100
If total demand is zero, the program uses 100% fulfilment.

5. Ranking Rules
Areas are ranked from most underserved to least underserved using:

Highest total shortage first.
If total shortages are equal, lowest fulfilment percentage first.
If still tied, area name in alphabetical order.
This provides a consistent comparison. The ranking is based on total shortage,
while fulfilment percentage is used as the first tie-breaker.

6. Algorithm
Start the program.
Read area-wise daily demand and supply data.
Check that area names and demand/supply lists are present.
Validate that lists are non-empty, have matching lengths, and contain
non-negative numeric values.
Check that all areas cover the same number of days.
Check that supply does not exceed demand for any area and day.
If validation errors exist, display them and stop.
For each area, calculate the shortage for every day.
Calculate total demand, total supply, total shortage, and fulfilment
percentage.
Sort areas using the ranking rules.
Display the comparison and identify the most underserved area.
Stop.
7. Flowchart
8. Pseudocode
START
    READ area-wise demand and supply data

    VALIDATE area names
    VALIDATE demand and supply lists
    VALIDATE matching number of days
    VALIDATE non-negative numeric values
    VALIDATE supply does not exceed demand

    IF data is invalid THEN
        DISPLAY validation errors
        STOP
    END IF

    FOR each area
        SET total_demand = sum of daily demand
        SET total_supply = sum of daily supply
        SET total_shortage = total_demand - total_supply

        FOR each day
            SET daily_shortage = demand - supply
        END FOR

        IF total_demand > 0 THEN
            CALCULATE fulfilment percentage
        ELSE
            SET fulfilment percentage = 100
        END IF

        SAVE area analysis
    END FOR

    SORT areas by:
        total shortage descending,
        fulfilment percentage ascending,
        area name ascending

    DISPLAY daily shortages and area totals
    DISPLAY underserved ranking
    DISPLAY most underserved area
STOP
9. Python Source Code
The complete Python program is available in main.py.

It uses basic Python concepts: dictionaries, lists, loops, conditional
statements, functions, arithmetic operations, and sorting.

10. How to Run
Install Python 3.

Download or clone this project.

Open a terminal in the project folder.

Run:

python main.py
To analyse your own data, edit the areas dictionary near the top of
main.py. Add each area with demand and supply lists containing the
daily quantities in litres.

11. Sample Test Cases
Test	Input condition	Expected result
1	Supply is less than demand	Positive shortage is calculated
2	Supply equals demand	Shortage is zero and fulfilment is 100%
3	Demand is zero and supply is zero	Fulfilment is 100%
4	Negative demand or supply	Validation error
5	Non-numeric quantity	Validation error
6	Demand and supply lists have different lengths	Validation error
7	Areas have different day counts	Validation error
8	Supply exceeds demand	Validation error
9	Two areas have equal total shortages	Fulfilment percentage is compared
10	Shortage and fulfilment are both tied	Area name is sorted alphabetically
12. Sample Output
For the sample data in main.py, the program produces:

WATER DISTRIBUTION FAIRNESS ANALYSIS
=================================================================

Area: North Zone
  Daily shortages: [200, 200, 250, 350, 250]
  Total demand: 6500 litres
  Total supply: 5250 litres
  Total shortage: 1250 litres
  Demand fulfilled: 80.77%

Area: East Zone
  Daily shortages: [200, 200, 200, 250, 250]
  Total demand: 4900 litres
  Total supply: 3800 litres
  Total shortage: 1100 litres
  Demand fulfilled: 77.55%

Area: South Zone
  Daily shortages: [50, 50, 50, 50, 50]
  Total demand: 5300 litres
  Total supply: 5050 litres
  Total shortage: 250 litres
  Demand fulfilled: 95.28%

Area: West Zone
  Daily shortages: [50, 50, 50, 50, 50]
  Total demand: 6000 litres
  Total supply: 5750 litres
  Total shortage: 250 litres
  Demand fulfilled: 95.83%

UNDERSERVED AREA RANKING
-----------------------------------------------------------------
1. North Zone - shortage: 1250 litres, fulfilment: 80.77%
2. East Zone - shortage: 1100 litres, fulfilment: 77.55%
3. South Zone - shortage: 250 litres, fulfilment: 95.28%
4. West Zone - shortage: 250 litres, fulfilment: 95.83%

Most underserved area: North Zone (1250 litres shortage)
13. Conclusion
The program compares water demand and supply across multiple areas and days.
It calculates daily and total shortages, measures the percentage of demand
fulfilled, and ranks areas using clear tie-breaking rules. For the sample
dataset, North Zone is the most underserved area, with a total shortage of
1,250 litres. The analysis can help identify areas that may need priority
attention in water distribution planning.

