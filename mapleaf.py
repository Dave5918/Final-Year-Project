import dash
from dash import html
import dash_leaflet as dl

# Initialize the app
app = dash.Dash(__name__)

# Kiambu County center (approximate coordinates)
kiambu_center = [ -1.1714, 36.8356 ]  # latitude, longitude

app.layout = html.Div(
    style={"height": "100vh", "display": "flex", "flexDirection": "column"},
    children=[
        # Upper Section (70%)
        html.Div(
            style={
                "flex": "7",
                "display": "grid",
                "gridTemplateColumns": "1fr 2fr 1fr",  # 3 columns
                "gap": "10px",
                "padding": "10px",
                "backgroundColor": "#e0d5d5"
            },
            children=[
                # Left column
                html.Div(
                    "Left Column Content",
                    style={
                        "backgroundColor": "white",
                        "border": "1px solid #ccc",
                        "borderRadius": "8px",
                        "padding": "10px"
                    },
                ),
                # Middle column with map
                html.Div(
                    dl.Map(
                        center=kiambu_center,
                        zoom=11,
                        children=[
                            dl.TileLayer(),
                            dl.Marker(position=kiambu_center, children=[dl.Popup("Kiambu County")])
                        ],
                        style={"width": "100%", "height": "100%", "borderRadius": "8px"}
                    ),
                    style={"backgroundColor": "white", "border": "1px solid #ccc", "borderRadius": "8px"},
                ),
                # Right column
                html.Div(
                    "Right Column Content",
                    style={
                        "backgroundColor": "white",
                        "border": "1px solid #ccc",
                        "borderRadius": "8px",
                        "padding": "10px"
                    },
                ),
            ],
        ),
        # Lower Section (30%)
        html.Div(
            "Visualization Panel",
            style={
                "flex": "3",
                "backgroundColor": "white",
                "borderTop": "2px solid #ccc",
                "padding": "10px"
            },
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True,port=4050)
