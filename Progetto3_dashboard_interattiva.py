import streamlit as st
import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px


data = [
    ["2025-01-10", "2025-01-12", "Furniture", "Chairs", 1200, 240, "Nord", "Lombardia", 4],
    ["2025-02-14", "2025-02-16", "Technology", "Phones", 1800, 360, "Nord", "Veneto", 3],
    ["2025-03-08", "2025-03-10", "Office Supplies", "Paper", 300, 60, "Centro", "Toscana", 10],
    ["2025-04-11", "2025-04-13", "Furniture", "Tables", 1500, 300, "Centro", "Lazio", 2],
    ["2025-05-09", "2025-05-11", "Technology", "Laptops", 2500, 500, "Nord", "Piemonte", 2],
    ["2025-06-18", "2025-06-20", "Office Supplies", "Binders", 450, 90, "Sud", "Campania", 8],
    ["2025-07-07", "2025-07-09", "Furniture", "Desks", 1300, 260, "Centro", "Emilia-Romagna", 3],
    ["2025-08-15", "2025-08-17", "Technology", "Monitors", 1600, 320, "Nord", "Liguria", 4],
    ["2025-09-12", "2025-09-14", "Office Supplies", "Storage", 700, 140, "Sud", "Puglia", 5],
    ["2025-10-06", "2025-10-08", "Furniture", "Bookcases", 1100, 220, "Centro", "Marche", 2],
    ["2025-11-19", "2025-11-21", "Technology", "Accessories", 900, 180, "Nord", "Lombardia", 6],
    ["2025-12-22", "2025-12-24", "Office Supplies", "Labels", 250, 50, "Sud", "Sicilia", 12]
]

columns = [
    "Order Date", "Ship Date", "Category", "Sub-Category",
    "Sales", "Profit", "Region", "State", "Quantity"
]

df = pd.DataFrame(data, columns=columns)

df[["Order Date", "Ship Date"]] = df[["Order Date", "Ship Date"]].astype("datetime64[ms]")
df["Year"] = df["Order Date"].dt.year

print(df["Year"])

totale_Vendite = df["Sales"].sum()
totale_profitti = df["Profit"].sum()
top_5_prodotti = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(5)


#Versione Streamlit

st.set_page_config(page_title="Dashboard Interattiva", layout="wide")


@st.cache_data 
def load_data():
    return df

df = load_data()

st.sidebar.header("Filtri")

categoria_selezionata = st.sidebar.multiselect(
    "Seleziona Categoria:",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

sotto_categoria_selezionata = st.sidebar.multiselect(
    "Seleziona_sotto-categoria:",
    options=df["Sub-Category"].unique(),
    default=df["Sub-Category"].unique()
)


df_filtered = df[(df["Category"].isin(categoria_selezionata)) & (df["Sub-Category"].isin(sotto_categoria_selezionata))]



st.title("📊 Dashboard Vendite")
st.markdown("##")


total_sales = df_filtered["Sales"].sum()
total_profits= df_filtered["Profit"].sum()


left_column, right_column = st.columns(2)
with left_column:
    st.metric(label="Vendite Totali", value=f"€ {total_sales:,}")
with right_column:
    st.metric(label="Profitti Totali", value=f"€ {total_profits}")
    

st.markdown("---")

#Versione Plotly Dash

app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1(children='Dashboard Interattiva'),
    
    html.Label('Seleziona Categoria:'),
    dcc.Dropdown(
        id='dropdown-categoria',
        options=[{'label': c, 'value': c} for c in df['Category'].unique()],
        value='Furniture', 
        clearable=False),


    html.Label('Seleziona Sotto-categoria:'),
    dcc.Dropdown(
        id='dropdown-sotto-categoria',
        options=[{'label': c, 'value': c} for c in df['Sub-Category'].unique()],
        value='Chairs',  # Valore di default
        clearable=False
    ),
    
    dcc.Graph(
        id='grafico-sales'
    )
])

@app.callback(
    Output('grafico-sales', 'figure'),
    [Input('dropdown-categoria', 'value'),
    Input('dropdown-sotto-categoria', 'value')])



def update_graph(selected_category, selected_sub_category):
    filtered_df = df[(df['Category'] == selected_category) & (df["Sub-Category"] == selected_sub_category)]
    

    fig = px.bar(filtered_df, x="Sub-Category", y="Sales", color="Region",
                 title=f"Vendite a {selected_category} - {selected_sub_category}")
    return fig


if __name__ == '__main__':
    app.run(debug=True)