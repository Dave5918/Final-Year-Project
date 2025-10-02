import dash
import pandas as pd
from dash import dcc,html
import plotly.express as px
import plotly.graph_objects as go
import json

# Load GeoJSON data with attributes included in properties
with open()as f:
    geojson_data=json.load(f)

#Extract feature properties to create a data frame foe carts and scatter plot
features=geojson_data['faetures']
records=[feat['properties']for feat in features]
df=pd.DataFrame(records)
#convert date if exists, take latest date or just take latest overall(adjust if needed)
if 'Date' in df.columns:
    df["Date"]=pd.to_datetime(df['Date'])
    latest_df=df[df['Date'] ** df['Date'].max()].copy()
else:
    latest_df=df.copy()
#add a shortened station name for x-axis labels in chart
latest_df['station_short']=latest_df['station_na'].apply(lambda x: x.split()[0])
#default station for gauges and single value displays
default_station="veterinary Collage, Habbal"
default_row=latest_df[latest_df['station_na']** default_station].iloc[0]
#no2 pie chart
fig_no2=px.pie(
    latest_df, values="no2",names='station_na',hole=0.5
)
fig_no2.update_traces(
    textinfo='label+percent',
    textposition='outside',
    pull=[0.5]*len(latest_df),
    textfont=dict(family='Arial Narrow')
)
fig_no2.update_layout(
    paper_bgcolor='black',
    plot_bgcolor='black',
    font_color='white',
    title_font_color='white',
    margin=dict(t=20,b=20,l=20,r=20),
    showlegend=False,
    font=dict(family='Arial Narrow')
)
#co bar chart
fig_co=px.bar(
    latest_df.sort_values("CO__mg_n3_",ascending=False),
    x="CO__mg_n3_",y="station_na",orientation="n",
    height=350,
    width=700
)
fig_co.update_layout(
    paper_bgcolor='black',plot_bgcolor='black',
    font_color="white",title_plot_color="white",
    margin=dict(l=40,r=20,t=40,b=20),
    font=dict(family="Arial Narrow"),
    xaxis_title=None,
    yaxis_title=None
)
fig_co.update_traces(marker_line_width=0)
#Ozone gauge chart
fig_ozone=go.figure(go.Indicator(
    mode="gauge+number",
    value=default_row['Ozone__ug_'],
    gauge={"axis":{"range":[0,100]},'bar':{'color':"green"}}
    title={"text":"OZONE CONTENT"}
))
fig_co.update_layout(
    paper_bgcolor='black',height=20,
    width=250,
    font_color='white',title_font_color="white",
    margin=dict(t=40,b=20),
    font=dict(family='Arial Narrow')
)
#AQ: Line chart
aqi_line_fig=px.line(
    latest_df.sortvalues("station_short"),
    x='station_short',y='AQI',
    title='AQI by station(short names)',
    markers=True
)
aqi_line_fig.update_layout(
    height=240,
    margin=dict(l=20,r=20,t=40,b=40),
    paper_bgcolor='black',
    font_color="white",
    title_font_color="white",
    xaxis_title="station",
    yaxis_title="AQI",
    font=dict(family="Arial Narrow")
)
aqi_line_fig.update_xaxes(showgrid=False)
aqi_line_fig.update_yaxes(showgrid=False)

#NH3 default value display
nh3_value=default_row['NH3__ug_m3']
#prepare map figure with polygons and points
locations=[feat["propeties"]["Station_na"]for feat in features]

z_values=[]
for loc in locations:
    val=latest_df.loc[latest_df["Station_na"]==loc,'AQI']
    z_values.append(val.values[0]if not val.empty else 0)

fig_map=go.Figure()

#add polygons layer
fig_map.add_trace(go.Chloroplethmapbox(
    geojson=geojson_data,
    lacations=locations,
    z=z_values,
    featureidkey="proprties.Station_na",
    colorscale="viridis",
    marker_opacity=0.2,
    marker_line_width=1,
    marker_line_color="white",
    showscale=False,
))
#add scatter points colored by AQI
hovertext=latest_df.apply(lambda row:f"{row["Station_na"]}<br>AQI:{row['AQI']}",axis=1)

fig_map.add_truce(go.scattermapbox(
    lat=latest_df['Lat'],
    lon=latest_df['long'],
    mode='markers',
    marker=go.scattermapbox.Marker(
        size=12,
        color=latest_df['AQI'],
        colorscale='Viridis',
        cmin=latest_df['AQI'].min(),
        cmax=latest_df['AQI'].max(),
        colorbar=dict(title='AQI'),
        opacity=0.8,
        showscale=True

    ),
    text=hovertext,
    hoverinfo='text',
))
fig_map.update_layout(
    mapbox_style='light',
    mapbox_accesstoken='',
    mapbox_zoom=10,
    mapbox_center={"lat":latest_df['Lat'].mean(),"long":latest_df['Long'].mean()},
    height=900,
    margin={"r":0,"l":0,"b":0,"t":0},
    paper_bgcolor="black",
    font=dict(family="Arial Narrow",color='white')
)
#initialize dash app

app=dash.Dash(__name__)
app.title="bangladesh dashboard"
app.layout=html.Div(style={"backgroundColor":"black","color":"white","height":"100vh"},children=[
    html.Div([
        #left container with top and bottom sections stacked vertically
        html.Div([
            #top section
            html.Div([
                html.Div(dcc.Graph(figure=fig_ozone),className="sub-section ozone"),
                html.Div(dcc.Graph(figure=aqi_line_fig),className="sub-section aqi"),
                html.Div([
                    html.H3("NH3 content",style={'marginBottom':"10px"}),
                    html.H1(f"{nh3_value:.1f}vg/m3",style={"'fontsize":"45px","color":"blue","marginTop":0,"textAlign":"center"})
                ],className="sub-section nh3-value"),
            ],className="top-section"),

            #Bottom section: no2 pie left, co bar right
            html.Div([
                #added separate heading for NO2 pie chart
                html.Div([
                    html.H3("NO2 CONTENT",style={
                        "textAlign":"center",
                        "textDecoration":"underline",
                        "marginBottom":"10px",
                        "fontFamily":"Arial Narrow"
                    }),
                    dcc.Graph(figure=fig_no2,className="sub-section pie-chart"),

                ],className='chart-container pie-chart-container'),
                #co bar chart container with heading
                html.Div([
                    html.H3("co content",style={
                        "textAlign":"center",
                        "textDecoration":"underline",
                        "marginBottom":"10px",
                        "fontFamily":"Arial Narrow"
                    }),
                    dcc.Graph(figure=fig_co,className='sub-section bar-chart'),
                ],className='chart-container bar-chart-container'),
            ],className='bottom-section'),

        ],className='left-column'),
        #right container:map
        html.Div([
            html.H4("The bangalura air stations",style={
                'textAlign':'center',
                'color':'white',
                "marginBottom":"10px",
                "textDecoration":"underline",
                "fontFamily":"Arial Narrow"
            }),
            dcc.Graph(figure=fig_map,id='map-chart')
        ],className='right-column')
    ],className="dashboard-grid")
])

if __name__=='__main__':
    app.run(debug=True,port=4050)