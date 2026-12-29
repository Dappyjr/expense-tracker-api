# check_app.py — run from project root:  python check_app.py
from app.main import app

print("MAIN FILE:", app.__module__, "\n")
print("ROUTES:")
for r in app.routes:
    print("  ", getattr(r, "path", r))

spec = app.openapi()
print("\n'/auth/login' IN SPEC:", "/auth/login" in spec.get("paths", {}))
print("SECURITY SCHEMES:", spec.get("components", {}).get("securitySchemes"))
print("GET /expenses/{expense_id} SECURITY:",
      spec["paths"].get("/expenses/{expense_id}", {}).get("get", {}).get("security"))
