----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Bases utilizada:

Flask (API), pylint, Post (BANCO), venv, sqlalchemy, pytest
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# .gitignore

**/__pycache__
.pytest_cache
venv
schema.db

# src/main/server/server.py

from flask import Flask
from src.main.routes.user_routes import user_routes_bp

app = Flask (__name__)

app.register.blueprint(user_routes_bp)

# run.py

from src.main.server.server import app

if __name__ == "__name__":
  app.run(host = "0.0.0.0", port = 3000)

# src/main/routes/users_route.py

from flask import Blueprint, jsonify

user_routes_bp = Blueprint("user_routes", __name__)

@user_routes_bp.route("/user", methods = ["POST"])

def registry_user():
  return jsonify({"rota": "Rota de cadastro"}), 200

# init/schema.sql

create table users(
  id integer primary key autoncrement,
  person_name text not null,
  age integer,
  height real
);

# case.py

class MinhaClasse:
  def __enter__(self):

# src/models/connection/db_connection_handler.py

from sqlalchemy import create_engine
from sqlalchemyorm import sessionmaker

class DbConnectionHandler:
  def __init__(self)
    self.__connection_string = "sqlite:///schema.db"
    self.__engine = self.__create_database_engine()
    self.session = None

  def __create_database_engine(self):
    engine = create_engine(self.__connection_string)
    return engine

  def __enter__(self):
    session_make = sesssionmaker(bind = self.engine)
    self.session = sessionn_make()
    return self

  def __close_(self, exc_type, exc_val, exc_tb):
    self.session.close()
    
# src/models/connections/db_connections_handler_text.py

from db_connection_hnadler import DbConectionHandler

@pytest.mark.skip(reason = "integration with DB")
def test_db_connection_handler():
  db_conn_handler = DbConnectionHanler()

  assert db_conn_handler.session is None 

  with db_conn_handler:
    assert db_conn_handler.session is not None

# src/models/connections/base.py

import sqlalchemy.orm import declative_base
Base = declarative_base()

# src/models/entities/users.py

# Pylint:disable=R0903

from sqlalchemy import Column, String, Integer, Float
from src.models.connection.base import Base

class Users(Base):
  __tablename__ = "users"

  id = Column(Integer, primary key = True, autoincrement = True)
  person_name = Column(String, nullable = False)
  age = Column(Integer)
  height = Column(Float)

  def __repr__(self):
    return f"Users [id={self.id}, person_name={self.person_name}]"
