import dash
from dash import dcc
from dash import html

# calling the dash

app=dash.Dash()

# specifying the layout

app.layout=html.Div([
    html.H1("Hello Dash"),
    html.Div("This is dash framework"),

    dcc.Dropdown([
        "Nairobi","Kisumu","Mombasa","Eldoret"

    ],
    placeholder="select a city",
        #disabled=True
    multi=False #multiple options
    ),
    html.Label("This is a slider"),
    dcc.Slider(
        min=1,
        max=100,
        value=20,

    )
])

# recalling & running

if __name__=='__main__':
    app.run(debug=True,port=4050)


