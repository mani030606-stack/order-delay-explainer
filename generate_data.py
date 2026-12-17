import csv, os, random
from datetime import date, timedelta

random.seed(18)
END = date(2026, 12, 10)
couriers = {"SpeedEx": .10, "BlueArrow": .20, "QuickShip": .30, "EcoCart": .40, "MetroPost": .55}
cities = ["Chennai", "Bengaluru", "Hyderabad", "Mumbai", "Pune", "Delhi", "Kolkata", "Coimbatore"]
notes = ["Heavy rain disrupted route", "Vehicle breakdown at hub", "Warehouse packing backlog",
         "Item out of stock, awaiting restock", "Customer not available at address",
         "Payment verification pending", "Sorting hub congestion", "Incorrect pin code on label"]
os.makedirs("data", exist_ok=True)
with open("data/orders.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order_id", "city", "courier", "order_date", "promised_date", "delivered_date", "delay_reason"])
    for i in range(1, 151):
        courier = random.choice(list(couriers))
        ordered = END - timedelta(days=random.randint(1, 60))
        promised = ordered + timedelta(days=random.randint(3, 7))
        late = random.random() < couriers[courier]
        delivered = promised + timedelta(days=random.randint(1, 6) if late else random.randint(-2, 0))
        delivered = max(delivered, ordered + timedelta(days=1))
        shown = "" if delivered > END or i % 25 == 0 else delivered
        reason = random.choice(notes) if late or (shown == "" and promised < date.today()) else ""
        w.writerow([f"ORD{i:04d}", random.choice(cities), courier, ordered, promised, shown, reason])
