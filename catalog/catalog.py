from storage.data import customers, orders, products
from metadata.profiler import profile_dataset

def build_catalog():
    catalog = {
        "customers": profile_dataset(customers),
        "orders": profile_dataset(orders),
        "products": profile_dataset(products),
    }

    catalog["orders"]["inds"] = [
        {
            "left_table": "orders",
            "left_column": "customer_id",
            "right_table": "customers",
            "right_column": "customer_id"
        }
    ]

    catalog["customers"]["inds"] = []
    catalog["products"]["inds"] = []

    return catalog


CATALOG = build_catalog()