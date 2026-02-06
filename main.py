import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# ---------------------------
# 1️ Load and clean data
# ---------------------------
df = pd.read_csv("SampleSuperstore.csv")

df["Postal Code"] = df["Postal Code"].astype(str)

text_cols = [
    "Ship Mode", "Segment", "Country", "City",
    "State", "Region", "Category", "Sub-Category"
]

for col in text_cols:
    df[col] = df[col].str.strip().str.title()

df = df.drop_duplicates()
df["Loss_Flag"] = df["Profit"] < 0

# ---------------------------
# 2️ Create Plotly Figures
# ---------------------------

segment_sales = df.groupby("Segment")["Sales"].sum().reset_index()
fig_segment = px.bar(
    segment_sales,
    x="Segment",
    y="Sales",
    color="Sales",
    color_continuous_scale=px.colors.sequential.Blues,
    title="Revenue by Segment"
)

top_products = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_top_products = px.bar(
    top_products,
    x="Sales",
    y="Sub-Category",
    orientation="h",
    color="Sales",
    color_continuous_scale=px.colors.sequential.Blues,
    title="Top 10 Products"
)

cat_sales = df.groupby("Category")["Sales"].sum().reset_index()
fig_category = px.bar(
    cat_sales,
    x="Sales",
    y="Category",
    orientation="h",
    color="Sales",
    color_continuous_scale=px.colors.sequential.Blues,
    title="Revenue by Category"
)

region_sales = df.groupby("Region")["Sales"].sum().reset_index()
fig_region = px.bar(
    region_sales,
    x="Sales",
    y="Region",
    orientation="h",
    color="Sales",
    color_continuous_scale=px.colors.sequential.Blues,
    title="Revenue by Region"
)

fig_discount_profit = px.scatter(
    df,
    x="Discount",
    y="Profit",
    color="Category",
    title="Discount vs Profit",
    hover_data=["Sub-Category", "Sales"]
)

# ---------------------------
# 3️ Apply Dark Theme
# ---------------------------
figures = [
    fig_segment,
    fig_top_products,
    fig_category,
    fig_region,
    fig_discount_profit
]

for fig in figures:
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white", family="Verdana", size=10),
        title_font=dict(size=12),
        margin=dict(l=40, r=20, t=30, b=30),
        height=260,
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=False),
    )

    fig.update_xaxes(title=None, nticks=5)
    fig.update_yaxes(title=None, nticks=6)


# ---------------------------
# 4️ Dash App
# ---------------------------
app = Dash(__name__)
app.title = "Superstore Dashboard"

glass_card = {
    "background": "rgba(255, 255, 255, 0.08)",
    "backdropFilter": "blur(12px)",
    "borderRadius": "16px",
    "padding": "8px",
    "boxShadow": "0 8px 32px rgba(0,0,0,0.4)",
}

app.layout = html.Div(
    style={
        "minheight": "100vh",
        "background": "linear-gradient(135deg, #0f2027, #203a43, #2c5364)",
        "padding": "12px",
        "overflow": "hidden",
        "fontFamily": "Verdana",
    },
    children=[

        html.H1(
            "Superstore Dashboard",
            style={
                "textAlign": "center",
                "marginBottom": "30px",
                "color": "white",
                # "WebkitTextStroke": "1.5px rgba(255, 0, 0, 1)",
                "fontSize": "28px",
                "marginTop": "0"
            },
        ),

        html.Div(
            style={
                "display": "grid",
                "gridTemplateColumns": "1fr 1fr 1fr",
                "gridTemplateRows": "1fr 1fr",
                "gap": "12px",
            },
            children=[

                html.Div(dcc.Graph(figure=fig_segment), style=glass_card),
                html.Div(dcc.Graph(figure=fig_top_products), style=glass_card),
                html.Div(dcc.Graph(figure=fig_category), style=glass_card),

                html.Div(dcc.Graph(figure=fig_region), style=glass_card),
                html.Div(
                    dcc.Graph(figure=fig_discount_profit),
                    style={**glass_card, "gridColumn": "span 2"},
                ),
            ],
        ),


        html.Div(
            style={
                "marginTop": "12px",
                "background": "rgba(0, 120, 255, 0.08)",
                "backdropFilter": "blur(12px)",
                "borderRadius": "16px",
                "padding": "14px",
                "boxShadow": "0 8px 32px rgba(0,0,0,0.4)",
                "color": "#e6f2ff",
            },
            children=[

                html.H3(
                    "Key Insights & Actionable Recommendations",
                    style={
                        "color": "#4da6ff",
                        "marginBottom": "10px",
                        "fontSize": "18px"
                    }
                ),

                html.Ul(
                    style={"lineHeight": "1.6", "fontSize": "14px"},
                    children=[

                        html.Li(
                            "Limit deep discounts on low-margin sub-categories. "
                            "High discount levels are strongly associated with negative profit."
                        ),

                        html.Li(
                            "Increase inventory and marketing focus on top-selling sub-categories "
                            "that consistently generate the highest revenue."
                        ),

                        html.Li(
                            "Expand sales efforts in high-performing regions where revenue concentration is strongest."
                        ),

                        html.Li(
                            "Review underperforming regions for cost optimization or region-specific pricing strategies."
                        ),

                        html.Li(
                            "Shift promotions toward high-profit categories rather than high-sales-only products."
                        ),
                    ],
                ),
            ],
        )

    ],
)

# ---------------------------
# 5️ Run Server
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)
