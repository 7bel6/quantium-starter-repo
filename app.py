import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px

app = Dash()
df = pd.read_csv("formated_sales_data.csv")
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)

fig = px.line(df, y="sales", title="Sales change in Pink Morsel")

app.layout = html.Div(children=[
    html.H1(children="Sales Change in Pink Morsel"),
    dcc.Graph(
        id='sales_chart',
        figure=fig
    )
])

if __name__ == '__main__':
    app.run(debug=True)
