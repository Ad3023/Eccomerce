from store.supplier_api import SupplierAPI

api = SupplierAPI()

tests = [
    ("IDENTITY", api.identity),
    ("CATEGORIES", api.categories),
    ("PRODUCTS", api.products),
]

for name, call in tests:
    print(f"\n=== {name} ===")
    try:
        result = call()
        print("STATUS: SUCCESS")
        print("RESPONSE TYPE:", type(result).__name__)
        if isinstance(result, dict):
            print("RESPONSE KEYS:", list(result.keys()))
            data = result.get("results", result.get("data", []))
            print("ITEM COUNT:", len(data) if isinstance(data, list) else "N/A")
        elif isinstance(result, list):
            print("ITEM COUNT:", len(result))
    except Exception as exc:
        print("STATUS: FAILED")
        print("ERROR:", str(exc))
