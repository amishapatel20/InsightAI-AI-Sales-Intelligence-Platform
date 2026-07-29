import plotly.express as px
import plotly.graph_objects as go


# ==========================================================
# COMMON LAYOUT
# ==========================================================

def apply_layout(fig, title=""):

    fig.update_layout(

        title=dict(
            text=title,
            x=0.02,
            font=dict(
                size=22,
                color="white",
                family="Inter"
            )
        ),

        paper_bgcolor="#111827",
        plot_bgcolor="#111827",

        font=dict(
            family="Inter",
            color="white"
        ),

        height=430,

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        hovermode="x unified",

        transition_duration=500,

        legend=dict(
            orientation="h",
            y=1.08,
            x=0,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=12)
        )
    )

    fig.update_xaxes(

        showgrid=False,
        zeroline=False,
        showline=False,
        tickfont=dict(size=12)
    )

    fig.update_yaxes(

        gridcolor="rgba(255,255,255,0.08)",
        zeroline=False,
        showline=False,
        tickfont=dict(size=12)
    )

    return fig


# ==========================================================
# LINE CHART
# ==========================================================

def line_chart(df, x, y, title=""):

    if "Year" in df.columns:

        fig = px.line(
            df,
            x=x,
            y=y,
            color="Year",
            markers=True,
            line_shape="spline"
        )

    else:

        fig = px.line(
            df,
            x=x,
            y=y,
            markers=True,
            line_shape="spline"
        )

    fig.update_traces(

        line=dict(width=4),

        marker=dict(
            size=8,
            line=dict(
                width=2,
                color="white"
            )
        ),

        hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>"
    )

    return apply_layout(fig, title)


# ==========================================================
# AREA CHART
# ==========================================================

def area_chart(df, x, y, title=""):

    if "Year" in df.columns:

        fig = px.area(
            df,
            x=x,
            y=y,
            color="Year"
        )

    else:

        fig = px.area(
            df,
            x=x,
            y=y
        )

    return apply_layout(fig, title)


# ==========================================================
# BAR CHART
# ==========================================================

def bar_chart(df, x, y, title=""):

    fig = px.bar(
        df,
        x=x,
        y=y,
        text_auto=".2s"
    )

    fig.update_traces(

        textposition="outside",

        hovertemplate="<b>%{x}</b><br>Sales: $%{y:,.0f}<extra></extra>"
    )

    return apply_layout(fig, title)


# ==========================================================
# HORIZONTAL BAR
# ==========================================================

def horizontal_bar_chart(df, x, y, title=""):

    fig = px.bar(
        df,
        x=x,
        y=y,
        orientation="h",
        text_auto=".2s"
    )

    fig.update_traces(

        textposition="outside",

        hovertemplate="<b>%{y}</b><br>Sales: $%{x:,.0f}<extra></extra>"
    )

    return apply_layout(fig, title)


# ==========================================================
# DONUT CHART
# ==========================================================

def donut_chart(df, names, values, title=""):

    fig = px.pie(
        df,
        names=names,
        values=values,
        hole=0.65
    )

    fig.update_traces(

        textposition="inside",

        textinfo="label+percent",

        hovertemplate="<b>%{label}</b><br>$%{value:,.0f}<br>%{percent}<extra></extra>",

        pull=[0.03] * len(df),

        marker=dict(
            line=dict(
                color="#111827",
                width=2
            )
        )
    )

    return apply_layout(fig, title)


# ==========================================================
# PIE CHART
# ==========================================================

def pie_chart(df, names, values, title=""):

    fig = px.pie(
        df,
        names=names,
        values=values
    )

    fig.update_traces(

        hovertemplate="<b>%{label}</b><br>$%{value:,.0f}<extra></extra>"
    )

    return apply_layout(fig, title)


# ==========================================================
# SCATTER
# ==========================================================

def scatter_chart(df, x, y, color=None, size=None, title=""):

    fig = px.scatter(
        df,
        x=x,
        y=y,
        color=color,
        size=size
    )

    fig.update_traces(

        marker=dict(size=12)
    )

    return apply_layout(fig, title)


# ==========================================================
# EMPTY CHART
# ==========================================================

def empty_chart(message):

    fig = go.Figure()

    fig.add_annotation(

        text=message,

        showarrow=False,

        font=dict(
            size=22,
            color="white"
        ),

        x=0.5,
        y=0.5
    )

    fig.update_layout(

        paper_bgcolor="#111827",

        plot_bgcolor="#111827",

        height=430,

        xaxis=dict(visible=False),

        yaxis=dict(visible=False)
    )

    return fig