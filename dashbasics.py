import dash
from dash import dcc
from dash import html

# calling the dash

app=dash.Dash()

# specifying the layout

app.layout=html.Div([
    html.H1("Hello Dash"),
    html.Div("This is dash framework")
])

# recalling & running

if __name__=='__main__':
    app.run(port=4050)


