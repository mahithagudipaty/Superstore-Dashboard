# **Superstore Interactive Dashboard**

An interactive dashboard built with HoloViz Panel and hvPlot to explore the Sample Superstore dataset. This personal project focuses on clean exploration, fast filtering, and clear visuals that surface sales and profit patterns across regions, categories, and time.

## Overview

This repository contains a custom coded Panel dashboard for retail analytics. It reads the Superstore CSV, exposes a small data API for the UI, and renders interactive views for KPIs, category performance, monthly trends, state level profit, and a top products table. The goal is a smooth, single window experience with a sidebar of filters and clear, drill friendly visuals.

**Dataset
File:** Sample - Superstore.csv

Typical columns include: Order Date, Ship Date, Ship Mode, Customer, Segment, City, State, Region, Category, Sub-Category, Product Name, Sales, Quantity, Discount, Profit.

The dashboard expects the CSV in the repository root. No external services are required.

## **Key Features**

* **Sidebar filters** for Region, Category, Sub-Category, and a Date Range picker
* **Tabbed layout** with views for:
* **KPIs** to summarize the current filter context
* **Sales by Category** to compare categories and sub-categories
* **Monthly Trends** for sales and profit over time
* **State wise Profit** to scan winners and laggards by state
* **Top 5 Products** under current filters
* **Fast interactions** using hvplot.pandas on a cached DataFrame
* **Clear API separation** in superstore_api.py for data access and filtering logic
