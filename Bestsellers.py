import pandas as pd
import plotly.express as px
import streamlit as st
import matplotlib.pyplot as plt

df = pd.read_csv("bestsellers with categories.csv")


df.columns = (
    df.columns.str.lower()
    .str.replace (" ", "")
)
print(df.columns)
st.set_page_config(page_title= "Libros más vendidos en Amazon", layout= "wide" )
st.title("Libros más vendidos en Amazon")

col1, col2, col3 = st.columns(3)
col1.metric("Precio promedio", round(df["price"].mean(),2))
col2.metric("Rating promedio", round(df["userrating"].mean(),2))
col3.metric("Total libros", df["name"].nunique())

st.subheader("Top 10 Highest Rated Books")

top_rating = (
    df[df["reviews"] > 1000]   
    .groupby("name")["userrating"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_top10 = px.bar(
    top_rating,
    x="userrating",
    y="name",
    orientation="h",
    labels={"userrating":"rating"}
)

st.plotly_chart(fig_top10, use_container_width=True)

st.subheader("Top 10 menos populares")

top_rating_menos = (
    df[df["reviews"] > 1000]   
    .groupby("name")["userrating"]
    .mean()
    .sort_values()
    .head(10)
    .reset_index()
)

fig_top10_menos = px.bar(
    top_rating_menos,
    x="userrating",
    y="name",
    orientation="h",
    labels={"userrating":"rating"}
)

st.plotly_chart(fig_top10_menos, use_container_width=True)

st.subheader("Relación precio vs popularidad")

calidad_precio = px.scatter(df, x="price", y="reviews", color="genre")
st.plotly_chart(calidad_precio, use_container_width=True)

st.subheader("Género y Rating")

gen_rat= df.groupby("genre")["userrating"].mean().reset_index()
fig_gen_rat = px.bar(gen_rat, x="genre", y="userrating", labels={"userrating": "rating"})
st.plotly_chart(fig_gen_rat, use_container_width=True)

st.subheader("Tendencias por años")

ten_year = df.groupby("year")["reviews"].sum().reset_index()
fig_ten_year = px.line(ten_year, x="year", y="reviews")
st.plotly_chart(fig_ten_year, use_container_width= True)

st.subheader("Autores más populares")
autor_popul = df.groupby("author")["reviews"].sum().sort_values(ascending= False).head(10).reset_index()
fir_auto_popul = px.bar(autor_popul, x="author", y="reviews")
st.plotly_chart(fir_auto_popul, use_container_width= True)

st.subheader("Autores con mejor valoración")
autor_rating = df.groupby("author")["userrating"].mean().sort_values(ascending= False).head(10).reset_index()
fig_autor_ratiing = px.bar(autor_rating, x="author", y="userrating", labels={"userrating": "rating"})
st.plotly_chart(fig_autor_ratiing, use_container_width= True)


