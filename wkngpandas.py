import dash
from dash import dcc
from dash import html
import numpy as np
import pandas as pd
import plotly.express as px
df=pd.read_csv("insurance.csv")
x_rand=np.random.randint(1000,10000,500)
y_rand=np.random.randint(5000,50000,500)
fig=px.scatter(df.age,df.charges,color=df.sex, hover_name=df.smoker,title="Simple scatter plot")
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
        figure=fig
           
        
    
    )
])

# recalling & running

if __name__=='__main__':
    app.run(debug=True,port=4050)


