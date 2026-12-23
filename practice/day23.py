"""
1. Start with an empty dictionary to gather the values
2. Go through all the amounts and skip those which are 0 or lower
3. Making sure that the values are lower() so it adds to the existing
4. Update each category with either the running sum (spend_by_category) or the maximum single expense (biggest_by_category).
5. Return the resulting dictionary (or {} if no entries qualify).
"""


def spend_by_category(expenses):
    totals = {}
    for expense in expenses:
        amount = expense["amount"]
        if amount <= 0:
            continue

        category = expense["category"].strip().lower()
        totals[category] = totals.get(category, 0) + amount

    return totals


print(
    spend_by_category(
        [
            {"category": "Food", "amount": 200},
            {"category": "food ", "amount": 50},
            {"category": "Rent", "amount": 900},
        ]
    )
)  # Expected: {'food': 250, 'rent': 900}

print(
    spend_by_category(
        [
            {"category": "Food", "amount": -5},
            {"category": "Taxi", "amount": 0},
        ]
    )
)  # Expected: {}

print(spend_by_category([]))  # Expected: {}

print(
    spend_by_category(
        [
            {"category": "Coffee", "amount": -10},
            {"category": "  COFFEE  ", "amount": 15},
            {"category": "coffee", "amount": 0},
        ]
    )
)  # Expected: {'coffee': 15}

print(
    spend_by_category(
        [
            {"category": "  Public Transit ", "amount": 40},
            {"category": "public transit", "amount": 60},
        ]
    )
)  # Expected: {'public transit': 100}

print(
    spend_by_category(
        [
            {"category": "Books", "amount": 1},
        ]
    )
)  # Expected: {'books': 1}


print("biggest_by_category")


def biggest_by_category(expenses):
    biggest = {}
    for expense in expenses:
        amount = expense["amount"]
        if amount <= 0:
            continue

        category = expense["category"].strip().lower()
        biggest[category] = max(biggest.get(category, 0), amount)

    return biggest


print(
    biggest_by_category(
        [
            {"category": "Food", "amount": 200},
            {"category": "food ", "amount": 50},
            {"category": "Rent", "amount": 900},
        ]
    )
)  # Expected: {'food': 200, 'rent': 900}

print(
    biggest_by_category(
        [
            {"category": "Food", "amount": -5},
            {"category": "Taxi", "amount": 0},
        ]
    )
)  # Expected: {}

print(biggest_by_category([]))  # Expected: {}

print(
    biggest_by_category(
        [
            {"category": "Coffee", "amount": -10},
            {"category": "  COFFEE  ", "amount": 15},
            {"category": "coffee", "amount": 0},
        ]
    )
)  # Expected: {'coffee': 15}

print(
    biggest_by_category(
        [
            {"category": "  Public Transit ", "amount": 40},
            {"category": "public transit", "amount": 60},
        ]
    )
)  # Expected: {'public transit': 60}

print(
    biggest_by_category(
        [
            {"category": "Books", "amount": 1},
        ]
    )
)  # Expected: {'books': 1}
