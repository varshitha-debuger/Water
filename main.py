
"""
Water Distribution Fairness Analysis
------------------------------------
Analyses area-wise water demand and supply over several days.
Calculates shortages and fulfilment percentages, compares areas,
and identifies the most underserved areas.
"""

# Sample data: quantities are in litres.
# Each area has demand and supplied water for each day.
areas = {
    "North Zone": {
        "demand": [1200, 1300, 1250, 1400, 1350],
        "supply": [1000, 1100, 1000, 1050, 1100]
    },
    "South Zone": {
        "demand": [1000, 1050, 1100, 1000, 1150],
        "supply": [950, 1000, 1050, 950, 1100]
    },
    "East Zone": {
        "demand": [900, 950, 1000, 1050, 1000],
        "supply": [700, 750, 800, 800, 750]
    },
    "West Zone": {
        "demand": [1100, 1150, 1200, 1250, 1300],
        "supply": [1050, 1100, 1150, 1200, 1250]
    }
}


def validate_data(area_data):
    """Validate area names, daily lists, and non-negative quantities."""
    errors = []
    expected_days = None

    if not area_data:
        errors.append("No area data was provided.")
        return errors

    for area, records in area_data.items():
        if not area:
            errors.append("An area has an empty name.")
            continue

        if "demand" not in records or "supply" not in records:
            errors.append("Demand or supply data is missing for " + area)
            continue

        demand = records["demand"]
        supply = records["supply"]

        if not isinstance(demand, list) or not isinstance(supply, list):
            errors.append("Demand and supply must be lists for " + area)
            continue

        if len(demand) == 0 or len(supply) == 0:
            errors.append("Daily data cannot be empty for " + area)
            continue

        if len(demand) != len(supply):
            errors.append("Demand and supply day counts differ for " + area)
            continue

        if expected_days is None:
            expected_days = len(demand)
        elif len(demand) != expected_days:
            errors.append("Number of days differs for " + area)

        for value in demand + supply:
            if not isinstance(value, (int, float)) or value < 0:
                errors.append("Invalid negative or non-numeric quantity for " + area)
                break

        for day in range(len(demand)):
            if isinstance(demand[day], (int, float)) and isinstance(supply[day], (int, float)):
                if supply[day] > demand[day]:
                    errors.append(
                        "Supply exceeds demand for {} on day {}".format(area, day + 1)
                    )

    return errors


def analyse_areas(area_data):
    """Calculate daily shortage and summary measures for each area."""
    results = []

    for area, records in area_data.items():
        total_demand = sum(records["demand"])
        total_supply = sum(records["supply"])
        total_shortage = total_demand - total_supply

        if total_demand > 0:
            fulfilment = (total_supply / total_demand) * 100
        else:
            fulfilment = 100.0
