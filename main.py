import pandas as pd
import plotly.express as px
import numpy as np
from dash import dcc



#Load data
dataRead = pd.read_csv('data/pop.csv', skiprows=4)

#graph init
dataRead_long = dataRead.melt(
    id_vars=['Country Name', 'Country Code'],
    value_vars=[str(year) for year in range(1960, 2025)],
    var_name='Year',
    value_name='Population'
)

#Interactive graph
dataRead_long['LogPopulation'] = np.log10(dataRead_long['Population'].clip(lower=1))

fig = px.choropleth(
    dataRead_long,
    locations='Country Code',
    locationmode='ISO-3',
    color='LogPopulation',
    color_continuous_scale='YlOrRd',
    range_color=[6, np.log10(dataRead_long['Population'].max())],
    title='World Population Over Time',
    custom_data=['Country Name', 'Country Code', 'Population', 'Year'],
    animation_frame='Year',
)


fig.update_layout(
    coloraxis_colorbar=dict(
        title='Population',
        tickmode='array',
        tickvals=[6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5],
        ticktext=['1M', '3M', '10M', '30M', '100M', '300M', '1B', '3B'],
        title_font=dict(size=14)
    )
)

fig.update_traces(hovertemplate=
    'Country: %{customdata[0]}<br>' +
    'Country Code: %{customdata[1]}<br>' +
    'Population: %{customdata[2]:,.0f}<br>+' +
    'Year: %{customdata[3]}'
)

for frame in fig.frames:
    for d in frame.data:
        d.hovertemplate = (
            'Country: %{customdata[0]}<br>'
            'Country Code: %{customdata[1]}<br>'
            'Population: %{customdata[2]:,.0f}<br>'
            'Year: %{customdata[3]}'
        )
fig.show()

#export
fig.write_html("population_dashboard.html")
print("Exporting done with the following name: population_dashboard.html")