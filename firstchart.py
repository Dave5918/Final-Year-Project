import dash
from dash import dcc
from dash import html

# calling the dash

app=dash.Dash()

# specifying the layout

app.layout=html.Div([
    html.H1("Hello Dash"),
    html.Div("Part2: Creating a chart"),

    dcc.Graph(
        id="Simple-graph",
        figure={
            "data":[
                {"x":[10,20,30,40,50,60],"y":[1.3,3.4,5.7,4.7,9.1],"type":"bar","name":"store-A"},
                {"x":[10,20,30,40,50,60],"y":[6.9,5.4,7.7,3.7,3.1],"type":"bar","name":"store-B"}
                

            ],
            "layout":{
                
                "title":"Simple Bar Chart"
            }
        }
    
    )
])

# recalling & running

if __name__=='__main__':
    app.run(port=4050)


