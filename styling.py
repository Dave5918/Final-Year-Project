import dash
from dash import dcc
from dash import html

# calling the dash

app=dash.Dash()

# specifying the layout

app.layout=html.Div([
    html.H1(children="Hello Dash",
           style={
            "textAlign":"center",
            "color":"Blue"
           }
    ),
    html.H3(children="Part2: Creating a chart",
             style={
                 "textAlign":"Center",
                 "color":"red"
             }),

    dcc.Graph(
        id="Simple-graph",
        figure={
            "data":[
                {"x":[10,20,30,40,50,60],"y":[1.3,3.4,5.7,4.7,9.1],"type":"bar","name":"store-A"},
                {"x":[10,20,30,40,50,60],"y":[6.9,5.4,7.7,3.7,3.1],"type":"bar","name":"store-B"}
                

            ],
            "layout":{
                "plot_bgcolor":"yellow",
                "title":"Simple Bar Chart",
                "font":{
                    "color":"blue"

                }
            }
        }
    
    )
])

# recalling & running

if __name__=='__main__':
    app.run(port=4050)


