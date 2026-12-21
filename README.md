# Data Analysis and Visualization with Python

## Overview

This repository contains practical coursework completed during my third year of a Bachelor's degree in Computer Science, specializing in Data Science at the University of Rouen Normandy (2026–2027).

The projects cover Python programming, data manipulation, text processing, probability and statistics, exploratory data analysis, unsupervised machine learning, dimensionality reduction, interactive data visualization and web dashboard development.

## Practical Work

| Notebook / Project | Topic | Description |
|---|---|---|
| TP1 | Python Fundamentals | Implementation of the FizzBuzz algorithm using loops, conditional statements, lists and string operations. |
| TP2 | Text Processing and Indexing | Text tokenization, inverted document indexing and keyword-based information retrieval using AND/OR queries. |
| TP3 | Python Comprehensions | Data manipulation using list, dictionary and set comprehensions, lambda functions and mathematical computations. |
| TP4 | Data Formats and Serialization | Data structure transformation, CSV file reading and writing, and JSON serialization and deserialization. |
| TP6 | Random Variables and Probability Distributions | Implementation of random variable generators, simulation of uniform, Bernoulli, binomial and Gaussian distributions, statistical analysis and synthetic data generation. |
| TP7 | Exploratory Data Analysis | Analysis of economic, social and environmental indicators using Pandas, descriptive statistics, data filtering, restructuring and correlation analysis. |
| TP8 | K-Means Clustering | Implementation of the K-Means algorithm from scratch, synthetic data generation, Euclidean distances, centroid updates and cluster visualization. |
| TP9 | Hierarchical Agglomerative Clustering | Implementation of hierarchical clustering from scratch with single, complete and average linkage methods, and visualization of intermediate partitions. |
| TP10 | Advanced Data Visualization | Creation of multidimensional visualizations, histograms, scatter plots, time-series charts and animated visualizations using Matplotlib. |
| TP11 | Interactive Data Visualization | Development of interactive visualizations using ipywidgets, dropdown menus, sliders, dynamic indicator selection and synchronized time-based animations. |
| TP12 | Principal Component Analysis (PCA) | Dimensionality reduction using Scikit-learn, covariance and correlation analysis, matrix transformations, feature standardization and explained variance analysis. |
| TP13 | Interactive Web Dashboard | Development of a multi-tab web application using Dash and Plotly, featuring dynamic filters, statistical indicators, multidimensional scatter plots, geographical maps and demographic rankings. |

## Interactive Web Dashboard

The Dash application provides an interactive interface for exploring economic, social, environmental and demographic indicators between 1960 and 2015.

The application contains three main sections:

- **Indicator Evolution:** Time-series visualization, country comparisons and dynamically calculated descriptive statistics.
- **Country Comparison:** Multidimensional scatter plots with customizable axes, bubble sizes, colors, logarithmic scales and Pearson correlation analysis.
- **Demographic Analysis:** Interactive geographical maps and dynamic rankings of the most populated countries.

The application uses reactive callbacks, multiple input and output dependencies, interactive components and customized interface styling.

## Technical Skills

### Programming and Data Processing

- Python programming and algorithm implementation
- Data structures and data manipulation
- Text processing and document indexing
- CSV and JSON serialization
- Data filtering, aggregation and restructuring
- DataFrame manipulation and transformation

### Probability and Statistics

- Random variable simulation
- Probability distributions
- Synthetic dataset generation
- Descriptive statistical analysis
- Covariance and Pearson correlation analysis
- Matrix transformations and feature standardization

### Machine Learning

- Unsupervised machine learning
- K-Means clustering from scratch
- Hierarchical agglomerative clustering from scratch
- Distance metrics and linkage methods
- Principal Component Analysis (PCA)
- Dimensionality reduction
- Explained variance analysis

### Data Visualization

- Statistical and multidimensional visualization
- Time-series analysis
- Interactive and animated visualizations
- Scatter plots and bubble charts
- Geographical visualization and choropleth maps
- Interactive data exploration with ipywidgets

### Web Application Development

- Interactive dashboard development with Dash
- Reactive programming using callbacks
- Multi-tab application architecture
- Dynamic filtering and synchronized visualizations
- HTML components and interface customization

## Technologies

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualization | Matplotlib, Plotly |
| Interactive Visualization | ipywidgets, ipympl |
| Web Applications | Dash, HTML, CSS |
| Development Environment | Jupyter Notebook, Visual Studio Code |
| Version Control | Git, GitHub |

## Installation

Install the required Python libraries:

```bash
pip install numpy pandas matplotlib scikit-learn jupyter ipywidgets ipympl plotly dash
```

## Running the Notebooks

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Alternatively, open the notebooks using Visual Studio Code with the Python and Jupyter extensions.

## Running the Dash Application

From the repository root directory, execute:

```bash
python app.py
```

Open the following address in your web browser:

http://127.0.0.1:8050/

## Dataset

Several practical exercises and the Dash application use the World Development Indicators dataset, containing economic, social, demographic and environmental indicators.

The dataset is not included in this repository due to its large file size.

Download it from Kaggle:

[World Development Indicators Dataset](https://www.kaggle.com/datasets/worldbank/world-development-indicators)

Extract the required CSV file and place it in the corresponding directory:

```
tp5/Indicators.csv/Indicators.csv
```

## Academic Context

- **University:** University of Rouen Normandy
- **Degree:** Bachelor's degree in Computer Science
- **Specialization:** Data Science
- **Academic Year:** 2026–2027
- **Module:** Data Analysis and Visualization

## Project Status

This repository contains 11 practical notebooks and one interactive web dashboard.

It documents my academic work, practical experience and technical progression in Data Science, Machine Learning, statistical analysis and interactive data visualization.
