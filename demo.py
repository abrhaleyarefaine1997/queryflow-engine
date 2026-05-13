# demo.py
from pprint import pprint

from core.orchestrator import run_query

def run_metadata_examples():

    print("\n================ FUNCTIONAL DEPENDENCY CHECK ================\n")

    fd_query = "check fd customer_id -> city"

    pprint(
        run_query(
            fd_query,
            table="customers"
        )
    )

    print("\n================ UNIQUENESS CHECK ================\n")

    unique_query = "check unique customer_id"

    pprint(
        run_query(
            unique_query,
            table="customers"
        )
    )

    print("\n================ DUPLICATE CHECK ================\n")

    duplicate_query = "find duplicates customer_id"

    pprint(
        run_query(
            duplicate_query,
            table="customers"
        )
    )

    print("\n================ INCLUSION DEPENDENCY CHECK ================\n")

    ind_query = (
        "check ind orders.customer_id ⊆ customers.customer_id"
    )

    pprint(
        run_query(ind_query)
    )

def run_sql_examples():

    print("\n================ SQL QUERY ================\n")

    sql_query = (
        "SELECT name, city FROM customers WHERE age > 30"
    )

    pprint(
        run_query(sql_query)
    )

    print("\n================ SQL SELECT ALL ================\n")

    sql_query_2 = (
        "SELECT * FROM orders"
    )

    pprint(
        run_query(sql_query_2)
    )

def main():

    print("\n=================================================")
    print("        QUERYFLOW ENGINE DEMONSTRATION")
    print("=================================================\n")

    run_metadata_examples()

    run_sql_examples()

if __name__ == "__main__":
    main()