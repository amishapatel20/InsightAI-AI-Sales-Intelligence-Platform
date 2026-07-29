from backend.data_loader import DataLoader
from backend.analytics import SalesAnalytics

# =====================================================
# Load Dataset
# =====================================================

loader = DataLoader("data/train.csv")
loader.load_data()
loader.preprocess_data()

df = loader.get_dataframe()

# =====================================================
# Analytics Engine
# =====================================================

analytics = SalesAnalytics(df)

print("=" * 60)
print("📊 INSIGHTAI BUSINESS INTELLIGENCE REPORT")
print("=" * 60)

# ================= KPIs =================

print("\n📌 KEY PERFORMANCE INDICATORS")
print("-" * 60)

print(f"Total Sales             : ${analytics.total_sales():,.2f}")
print(f"Total Orders            : {analytics.total_orders()}")
print(f"Total Customers         : {analytics.total_customers()}")
print(f"Total Products          : {analytics.total_products()}")
print(f"Average Order Value     : ${analytics.average_order_value():,.2f}")
print(f"Average Customer Sales  : ${analytics.average_customer_sales():,.2f}")

# ================= SALES =================

print("\n🌍 Sales by Region")
print("-" * 60)
print(analytics.sales_by_region())

print("\n📦 Sales by Category")
print("-" * 60)
print(analytics.sales_by_category())

print("\n👥 Sales by Segment")
print("-" * 60)
print(analytics.sales_by_segment())

print("\n🚚 Sales by Shipping Mode")
print("-" * 60)
print(analytics.sales_by_ship_mode())

# ================= RANKINGS =================

print("\n🏆 Top 10 Products")
print("-" * 60)
print(analytics.top_products())

print("\n⭐ Top 10 Customers")
print("-" * 60)
print(analytics.top_customers())

print("\n🗺️ Top 10 States")
print("-" * 60)
print(analytics.top_states())

# ================= TRENDS =================

print("\n📈 Monthly Sales (First 10)")
print("-" * 60)
print(analytics.monthly_sales().head(10))

print("\n📅 Quarterly Sales")
print("-" * 60)
print(analytics.quarterly_sales())

print("\n📊 Yearly Sales")
print("-" * 60)
print(analytics.yearly_sales())

# ================= PARETO =================

print("\n🔥 Pareto Analysis (Top 10 Products)")
print("-" * 60)
print(analytics.pareto_products().head(10))