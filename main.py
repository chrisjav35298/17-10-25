import pandas as pd
import sqlalchemy

# Crear conexión a la base de datos Sakila (ajustar usuario y contraseña)
engine = sqlalchemy.create_engine("mysql+pymysql://nombre_usuario:contraseña@localhost/sakila")

# Cargar tablas relevantes
film = pd.read_sql("SELECT * FROM film", engine)
category = pd.read_sql("SELECT * FROM category", engine)
film_category = pd.read_sql("SELECT * FROM film_category", engine)
actor = pd.read_sql("SELECT * FROM actor", engine)
film_actor = pd.read_sql("SELECT * FROM film_actor", engine)
rental = pd.read_sql("SELECT * FROM rental", engine)
payment = pd.read_sql("SELECT * FROM payment", engine)
customer = pd.read_sql("SELECT * FROM customer", engine)
store = pd.read_sql("SELECT * FROM store", engine)
