"""
Filename: superstore_dashboard.py
Author: Mahitha Gudipaty and Bavishya Bachu

Description:
Creates a Holoviz Panel dashboard to explore Superstore sales data.
The dashboard includes filter widgets in a sidebar and tabs for KPI display,
sales by category, monthly trends, state-wise profit analysis, and a top 5 products table.

Output:
Interactive dashboard served on localhost, auto-launches in browser.
"""

import panel as pn
import pandas as pd
import hvplot.pandas
from superstore_api import SuperstoreAPI

# SETUP
# Enable Panel extension to use widgets and layout
pn.extension()

# Load the dataset using superstore_api
# This processes the CSV file and adds extra columns for filtering
api = SuperstoreAPI("Sample - Superstore.csv")
df = api.get_data()

# FILTER WIDGETS
# These widgets appear in the sidebar and allow users to filter the dataset.
# Each one controls a different dimension of the data: region, category, date, etc.

# MultiChoice widget for selecting one or more regions (e.g., East, West, South)
# options = full list of regions from dataset
# value = default selected values (all regions selected by default)
region_widget = pn.widgets.MultiChoice(
    name="Region",                           # Label that appears above the widget
    options=api.get_regions(),               # Dynamic list of all regions from dataset
    value=api.get_regions(),                 # All regions selected by default
    sizing_mode="stretch_width"             # Widget stretches to fill available sidebar width
)

# MultiChoice widget for selecting one or more product categories (e.g., Furniture, Technology)
category_widget = pn.widgets.MultiChoice(
    name="Category",                         # Widget label
    options=api.get_categories(),            # List of available categories
    value=api.get_categories(),              # All categories selected by default
    sizing_mode="stretch_width"             # Auto-adjusts to width of sidebar
)

# MultiChoice widget for selecting sub-categories (e.g., Binders, Phones)
# This starts empty and updates based on selected categories
subcategory_widget = pn.widgets.MultiChoice(
    name="Sub-Category",                     # Widget label
    options=api.get_subcategories(),         # List of sub-categories (not filtered at start)
    value=[],                                # Starts with no selections
    sizing_mode="stretch_width"
)

# DateRangeSlider widget for selecting a date range based on order dates
# This lets the user view sales between any two dates in the dataset
date_widget = pn.widgets.DateRangeSlider(
    name="Order Date Range",                 # Widget label
    start=api.get_date_range()[0],           # Earliest date in the dataset
    end=api.get_date_range()[1],             # Latest date in the dataset
    value=api.get_date_range(),              # Default selection is the full date range
    sizing_mode="stretch_width"
)

# Toggle switch that lets the user sort bar charts by value
# When enabled, charts like "Sales by Category" will be sorted from highest to lowest
sort_toggle = pn.widgets.Toggle(
    name="Sort by Value",                    # Toggle label
    value=True,                              # Toggle is turned on by default
    sizing_mode="stretch_width"
)

# Button that resets all filters to their original state
# When clicked, it triggers the reset_filters function
reset_button = pn.widgets.Button(
    name="Reset Filters",                    # Button label
    button_type="warning",                   # Makes the button yellow for visibility
    sizing_mode="stretch_width"
)


# RESET FUNCTION
# This function clears all selected filters and resets them to default values.

def reset_filters(event):
    """
    Resets all filter widgets to their default values.

    Parameters:
        event (panel.widgets.ButtonClickEvent): The event triggered by the reset button click.

    Returns:
        None
    """
    region_widget.value = api.get_regions()
    category_widget.value = api.get_categories()
    subcategory_widget.value = []
    date_widget.value = api.get_date_range()

# Attach the reset function to the button click event
reset_button.on_click(reset_filters)

# FILTER FUNCTION
# This function uses the API to return the dataset after applying all active filters.

def get_filtered(region, category, subcategory, date_range):
    """
    Applies user-selected filters to the dataset.

    Parameters:
        region (list): List of selected regions.
        category (list): List of selected categories.
        subcategory (list): List of selected sub-categories.
        date_range (tuple): Start and end dates selected via the DateRangeSlider.

    Returns:
        pandas.DataFrame: Filtered DataFrame based on selected inputs.
    """
    return api.filter_data(region, category, subcategory, date_range)

# VISUALIZATION FUNCTIONS
# These functions define what each tab shows (e.g., bar chart, line graph, metrics).
# They each return a visual element built from the filtered dataset.

def kpi_display(region, category, subcategory, date_range):
    """
    Computes and displays key performance indicators (KPIs) such as total sales,
    number of orders, and total profit for the filtered dataset.

    Parameters:
        region (list): Selected regions.
        category (list): Selected categories.
        subcategory (list): Selected sub-categories.
        date_range (tuple): Selected date range.

    Returns:
        panel.layout.Column: Column panel displaying formatted KPI text.
    """
    df = get_filtered(region, category, subcategory, date_range)
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].nunique()

    # Return 3 KPIs in a vertical layout
    return pn.Column(
        f"### 💰 Total Sales: ${total_sales:,.2f}",
        f"### 📦 Total Orders: {total_orders}",
        f"### 📈 Total Profit: ${total_profit:,.2f}",
        sizing_mode="stretch_width"
    )

def sales_by_category(region, category, subcategory, date_range, sort=True):
    """
    Generates a bar chart showing total sales grouped by product category.

    Parameters:
        region (list): Selected regions.
        category (list): Selected categories.
        subcategory (list): Selected sub-categories.
        date_range (tuple): Selected date range.
        sort (bool): Whether to sort categories by sales amount (default is True).

    Returns:
        holoviews.core.overlay.Overlay: Bar chart of sales by category.
    """
    df = get_filtered(region, category, subcategory, date_range)
    sales = df.groupby("Category")["Sales"].sum()
    if sort:
        sales = sales.sort_values(ascending=False)

    # Bar chart of category-level sales
    return sales.hvplot.bar(
        title="Sales by Category",
        xlabel="Category",
        ylabel="Sales ($)",
        rot=45,
        height=350
    )

def sales_trend(region, category, subcategory, date_range):
    """
    Creates a line chart to show monthly trends in sales and profit.

    Parameters:
        region (list): Selected regions.
        category (list): Selected categories.
        subcategory (list): Selected sub-categories.
        date_range (tuple): Selected date range.

    Returns:
        holoviews.core.overlay.Overlay: Line chart showing sales and profit trends over time.
    """
    df = get_filtered(region, category, subcategory, date_range)
    monthly = df.groupby("Order_Month")[["Sales", "Profit"]].sum()

    # Line chart over time
    return monthly.hvplot.line(
        title="Monthly Sales and Profit Trends",
        xlabel="Month",
        ylabel="Amount",
        height=350
    )

def profit_by_state(region, category, subcategory, date_range):
    """
    Produces a bar chart showing profit by U.S. state.

    Parameters:
        region (list): Selected regions.
        category (list): Selected categories.
        subcategory (list): Selected sub-categories.
        date_range (tuple): Selected date range.

    Returns:
        holoviews.core.overlay.Overlay: Color-encoded bar chart of profit by state.
    """
    df = get_filtered(region, category, subcategory, date_range)
    state_profit = df.groupby("State")["Profit"].sum().reset_index()

    # Color bar chart by profit value
    return state_profit.hvplot.bar(
        x="State",
        y="Profit",
        rot=90,
        title="Profit by State",
        color="Profit",
        cmap="coolwarm",
        height=350
    )

def top_products(region, category, subcategory, date_range):
    """
    Displays a table of the top 5 products by sales along with their categories.

    Parameters:
        region (list): Selected regions.
        category (list): Selected categories.
        subcategory (list): Selected sub-categories.
        date_range (tuple): Selected date range.

    Returns:
        panel.pane.DataFrame: Table pane displaying top 5 products and their sales.
    """
    df = get_filtered(region, category, subcategory, date_range)
    top = df.groupby(["Product_Name", "Category"])["Sales"].sum().sort_values(ascending=False).head(5).reset_index()
    top.columns = ["Product Name", "Category", "Sales"]

    # Show top products in a small table
    return pn.pane.DataFrame(top, sizing_mode="stretch_width")

# BINDINGS
# We use pn.bind to link each widget to its corresponding visualization.
# This way, changes to the widget values automatically update the graphs.

kpis = pn.bind(kpi_display, region_widget, category_widget, subcategory_widget, date_widget)
sales_plot = pn.bind(sales_by_category, region_widget, category_widget, subcategory_widget, date_widget, sort_toggle)
trend_plot = pn.bind(sales_trend, region_widget, category_widget, subcategory_widget, date_widget)
state_plot = pn.bind(profit_by_state, region_widget, category_widget, subcategory_widget, date_widget)
top_table = pn.bind(top_products, region_widget, category_widget, subcategory_widget, date_widget)

# TABS
# Each tab shows a different visualization made from the current filtered dataset.

output_tabs = pn.Tabs(
    ("📊 KPIs", pn.Column(kpis, sizing_mode="stretch_width")),
    ("📁 Sales by Category", pn.Column(sales_plot, sizing_mode="stretch_width")),
    ("📈 Monthly Trends", pn.Column(trend_plot, sizing_mode="stretch_width")),
    ("🗺 Profit by State", pn.Column(state_plot, sizing_mode="stretch_width")),
    ("🏆 Top 5 Products", pn.Column(top_table, sizing_mode="stretch_width")),
    sizing_mode="stretch_width"
)

# SIDEBAR
# Create the vertical panel on the left-hand side that holds all widgets.

sidebar = pn.Column(
    "### Filter Options",
    region_widget,
    category_widget,
    subcategory_widget,
    date_widget,
    sort_toggle,
    reset_button,
    width=275
)

# LAYOUT
# Combine sidebar and main content into one horizontal row.
# Then place that row inside a vertical layout.

layout = pn.Column(
    pn.Row(
        sidebar,
        pn.Spacer(width=10),
        pn.Column(output_tabs, sizing_mode="stretch_width"),
        sizing_mode="stretch_width"
    ),
    sizing_mode="stretch_width"
)

# SERVER LAUNCH
# This section launches the Panel server and automatically opens the dashboard in a browser.

import webbrowser
from threading import Timer
from panel.io.server import serve

def open_browser():
    """
    Opens the dashboard in the browser automatically.
    """
    webbrowser.open_new("http://localhost:5006")

# Launch server after a short delay so the browser opens reliably
Timer(1, open_browser).start()
serve(layout, port=5006, show=False)
