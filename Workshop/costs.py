def line_cost(row):
    return row["price"] * row["quantity"]


def order_total(order):
    total = 0
    for row in order:
        total += line_cost(row)
    return total