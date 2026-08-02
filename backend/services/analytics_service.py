from backend.analytics import SalesAnalytics


class AnalyticsService:
    """
    Service layer responsible for:

    - Dataset filtering
    - KPI generation
    - Chart data
    - Filter options

    This service acts as the bridge between the
    FastAPI endpoints and the analytics engine.
    """

    def __init__(self, dataframe):
        self.original_df = dataframe

    # =====================================================
    # FILTER DATAFRAME
    # =====================================================

    def get_filtered_dataframe(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Returns a filtered dataframe based on the
        selected dashboard filters.
        """

        df = self.original_df.copy()

        if year != "All":
            try:
                selected_year = int(year)
            except ValueError as error:
                raise ValueError("year must be 'All' or a four-digit year.") from error
            df = df[df["Year"] == selected_year]

        if region != "All":
            df = df[df["Region"] == region]

        if category != "All":
            df = df[df["Category"] == category]

        if segment != "All":
            df = df[df["Segment"] == segment]

        return df

    # =====================================================
    # ANALYTICS OBJECT
    # =====================================================

    def _get_analytics(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Creates a SalesAnalytics instance using the
        filtered dataframe.
        """

        df = self.get_filtered_dataframe(
            year,
            region,
            category,
            segment,
        )

        return SalesAnalytics(df)

    # =====================================================
    # FILTERED DATAFRAME
    # =====================================================

    def get_dataframe(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Returns the filtered dataframe.

        Useful for:
        - AI
        - Forecasting
        - Reports
        - ML models
        """

        return self.get_filtered_dataframe(
            year,
            region,
            category,
            segment,
        )

    # =====================================================
    # KPI SUMMARY
    # =====================================================

    def get_summary(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        return {
            "total_sales": analytics.total_sales(),
            "total_orders": analytics.total_orders(),
            "total_customers": analytics.total_customers(),
            "total_products": analytics.total_products(),
            "average_order_value": analytics.average_order_value(),
            "average_customer_sales": analytics.average_customer_sales(),
        }

    # =====================================================
    # MONTHLY SALES
    # =====================================================

    def get_monthly_sales(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        return analytics.monthly_sales().to_dict(
            orient="records"
        )

    # =====================================================
    # REGION SALES
    # =====================================================

    def get_region_sales(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        return (
            analytics
            .sales_by_region()
            .reset_index(name="Sales")
            .to_dict(orient="records")
        )

    # =====================================================
    # CATEGORY SALES
    # =====================================================

    def get_category_sales(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        return (
            analytics
            .sales_by_category()
            .reset_index(name="Sales")
            .to_dict(orient="records")
        )

    # =====================================================
    # TOP PRODUCTS
    # =====================================================

    def get_top_products(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
        n=10,
    ):

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        return (
            analytics
            .top_products(n)
            .reset_index(name="Sales")
            .to_dict(orient="records")
        )

    # =====================================================
    # FILTER OPTIONS
    # =====================================================

    def get_years(self):
        """
        Returns all available years.
        """

        years = sorted(
            self.original_df["Year"]
            .dropna()
            .unique()
            .tolist()
        )

        return ["All"] + [str(year) for year in years]

    def get_regions(self):
        """
        Returns all available regions.
        """

        regions = sorted(
            self.original_df["Region"]
            .dropna()
            .unique()
            .tolist()
        )

        return ["All"] + regions

    def get_categories(self):
        """
        Returns all available categories.
        """

        categories = sorted(
            self.original_df["Category"]
            .dropna()
            .unique()
            .tolist()
        )

        return ["All"] + categories

    def get_segments(self):
        """
        Returns all available customer segments.
        """

        segments = sorted(
            self.original_df["Segment"]
            .dropna()
            .unique()
            .tolist()
        )

        return ["All"] + segments