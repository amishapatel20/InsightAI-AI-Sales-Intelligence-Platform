import pandas as pd


class SalesAnalytics:
    """
    Performs business analytics on the sales dataset.

    Responsibilities:
    - KPI calculations
    - Sales aggregations
    - Trend analysis
    - Rankings
    - Business insights
    """

    def __init__(self, dataframe):
        """
        Initialize the analytics engine.
        """
        self.df = dataframe.copy()

    # =====================================================
    # KPI METHODS
    # =====================================================

    def total_sales(self):
        """Return total sales."""
        return round(self.df["Sales"].sum(), 2)

    def total_orders(self):
        """Return total unique orders."""
        return self.df["Order ID"].nunique()

    def total_customers(self):
        """Return total unique customers."""
        return self.df["Customer ID"].nunique()

    def total_products(self):
        """Return total unique products."""
        return self.df["Product ID"].nunique()

    def average_order_value(self):
        """Return average order value."""

        orders = self.total_orders()

        if orders == 0:
            return 0

        return round(
            self.total_sales() / orders,
            2,
        )

    def average_customer_sales(self):
        """Return average sales per customer."""

        customers = self.total_customers()

        if customers == 0:
            return 0

        return round(
            self.total_sales() / customers,
            2,
        )

    # =====================================================
    # PROFIT ANALYTICS
    # =====================================================

    def total_profit(self):
        """Return total profit."""

        if "Profit" not in self.df.columns:
            return 0

        return round(
            self.df["Profit"].sum(),
            2,
        )

    def profit_margin(self):
        """Return overall profit margin (%)."""

        if "Profit" not in self.df.columns:
            return 0

        sales = self.total_sales()

        if sales == 0:
            return 0

        return round(
            (self.total_profit() / sales) * 100,
            2,
        )

    # =====================================================
    # SALES DISTRIBUTION
    # =====================================================

    def sales_by_region(self):
        return (
            self.df.groupby("Region")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    def sales_by_state(self):
        return (
            self.df.groupby("State")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    def sales_by_city(self):
        return (
            self.df.groupby("City")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    def sales_by_category(self):
        return (
            self.df.groupby("Category")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    def sales_by_subcategory(self):
        return (
            self.df.groupby("Sub-Category")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    def sales_by_segment(self):
        return (
            self.df.groupby("Segment")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    def sales_by_ship_mode(self):
        return (
            self.df.groupby("Ship Mode")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    # =====================================================
    # SALES TRENDS
    # =====================================================

    def monthly_sales(self):
        return (
            self.df.groupby(["Year", "Month"])["Sales"]
            .sum()
            .reset_index()
        )

    def quarterly_sales(self):
        return (
            self.df.groupby(["Year", "Quarter"])["Sales"]
            .sum()
            .reset_index()
        )

    def yearly_sales(self):
        return (
            self.df.groupby("Year")["Sales"]
            .sum()
            .reset_index()
        )

    def monthly_growth(self):
        """
        Month-over-month growth (%).
        """

        monthly = self.monthly_sales()

        if len(monthly) < 2:
            monthly["Growth %"] = 0
            return monthly

        monthly["Growth %"] = (
            monthly["Sales"]
            .pct_change()
            * 100
        )

        monthly["Growth %"] = (
            monthly["Growth %"]
            .round(2)
            .fillna(0)
        )

        return monthly

    # =====================================================
    # RANKINGS
    # =====================================================

    def top_products(self, n=10):
        return (
            self.df.groupby("Product Name")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(n)
        )

    def top_customers(self, n=10):
        return (
            self.df.groupby("Customer Name")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(n)
        )

    def top_states(self, n=10):
        return (
            self.df.groupby("State")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(n)
        )

    # =====================================================
    # BUSINESS INSIGHTS
    # =====================================================

    def best_month(self):
        """
        Highest sales month.
        """

        monthly = (
            self.df.groupby("Month")["Sales"]
            .sum()
        )

        if monthly.empty:
            return None

        return monthly.idxmax()

    def worst_month(self):
        """
        Lowest sales month.
        """

        monthly = (
            self.df.groupby("Month")["Sales"]
            .sum()
        )

        if monthly.empty:
            return None

        return monthly.idxmin()

    def top_segment(self):
        """
        Best performing customer segment.
        """

        segment = (
            self.df.groupby("Segment")["Sales"]
            .sum()
        )

        if segment.empty:
            return None

        return segment.idxmax()

    def top_ship_mode(self):
        """
        Best performing shipping mode.
        """

        ship = (
            self.df.groupby("Ship Mode")["Sales"]
            .sum()
        )

        if ship.empty:
            return None

        return ship.idxmax()

    # =====================================================
    # PARETO ANALYSIS
    # =====================================================

    def pareto_products(self):
        """
        Returns cumulative sales percentage
        for Pareto analysis.
        """

        sales = (
            self.df.groupby("Product Name")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

        cumulative = (
            sales.cumsum()
            / sales.sum()
            * 100
        )

        return pd.DataFrame({
            "Sales": sales,
            "Cumulative %": cumulative,
        })