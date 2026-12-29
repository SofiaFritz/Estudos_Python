----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Bases utilizada:

Flask (API), pylint, Post (BANCO), venv, sqlalchemy, pytest, DBeaver, pydantic

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# .gitignore

**/__pycache__
.pytest_cache
venv
schema.db

# .vscode/settings.json

{
    "file.exclude": {
        "**/*.pyc": {"when": "$(basename).py"},
        "**/__pycache__": True,
        "**/*.pytest_cache: True,
    }
}

# pylintrc

# pylint --generate-rcfile > .pylintrc

[MAIN]

disable = 
    C0114, # Module
    C0115, # Classes
    C0116, # Funções
    W0703, # Exceções genéricas
        
# requeriments.txt

# venv/bin/pip3 freeze > requeriments.txt

annotated-types==0.7.0
astroid==3.3.9
blinker==1.9.0
click==8.1.8
dill==0.4.0
Flask==3.1.0
greenlet==3.2.2
iniconfig==2.1.0
isort==6.0.1
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.2
mccabe==0.7.0
packaging==25.0
platformdirs==4.3.7
pluggy==1.5.0
pydantic==2.11.4
pydantic-core==2.33.2
pylint==3.3.6
pytest==8.3.5
SQLAlchemy==2.0.40
tomlkit==0.13.2
typing-inspection==0.4.0
typing_extensions==4.13.2
Werkzeug==3.1.3
        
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
from src.views.http_types.http_request import HttpRequest

from src.main.composer.user_creator_composer import user_creator_composer
from src.main.composer.user_finder_composer import user_finder_composer
    
user_routes_bp = Blueprint("user_routes", __name__)

@user_routes_bp.route("/user", methods = ["POST"])

def registry_user():
    http_request = HttpRequest(body = request.json)
    
    user_creator = user_creator_composer()
    http_response = user_creator.handle_insert_new_user(http_request)
    
    return jsonify(http_response.body), http_response.status_code

@user_routes_bp.route("/user/find/<person_name>", methods = ["POST"])

def find_user(person_name):
    http_request = HttpRequest(param = ("person_name": person_name))
        
    user_finder = user_finder_composer()
    http_response = user_finder.handle_find_by_person_name(http_request)
        
    return jsonify(http_response.body), http_response.status_code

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

# src/models/repositories/user_repository.py

from src.models.connection.db_connection__handler import DbConnectionHandler
from src.models.entities.users import Users
from .interfaces.users_repository import UsersRepositoryInterface

class UsersRepository(UsersRepositoryInterface):
        def __init__(self, db_conn_handler: DbConnectionHandler):
            self.__db_conn_handler = db_conn_handler
        
        def insert_user(self, person_name: str, age: int, height: float): -> None:
            with self.__db_conn_handler as database:
                try:
                    new_user = Users(
                  person_name = person_name,
                  age = age,
                  height = height
                )
                database.session.add(new_user)
                database.session.commit()
              except Exception as exception:
                database.session.rollback()
                raise exception
    
        def select_user(self, person_name: str): -> list[Users]:
            with self.__db_conn_handler as database:
              users = (
                database.session
                  .query(Users)
                  .filter(Users.person_name == persona_name)
                  .all()
              )
              return users

# src/models/repositories/user_repository_test.py

from src.models.connection.db_connection__handler import DbConnectionHandler
from users_repository import UsersRepository

@pytest.mark.skip(reason = "Insert in DB")
def test_users_repository():
    db_conn = DbConnectionHandler()
    user_repo = UsersRepository(db_conn)
    
    person_name = "Teste"
    age = 15
    height = 1.63
      
    users_repo.insert_user(persona_name, age, height)
    users = users_repo.select_user(person_name)
      
    assert isinstance(users, list)
    assert len(users) == 1
    assert users[0] person_name == person_name
    assert users[0] age == age
    assert users[0] height == person_name

# src/controllers/user_creator.py

from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface
from src.interfaces.user_creator import UserCreatorInterface
from src.models.errors.error_types.http_bad_request import HttpBadRequestError
        
class UserCreator(UserCreatorInterface):
    def __init__(self, users_repository: UsersRepositoryInterface): # Inversão de dependência - D SOLID
        self.__users_repo = users_repository

    def insert_new_user(self, person_name: str, age: int, height: float) -> dict:
        self.__check_if_user_exist(person_name)
        self.__create_new_user(person_name, age, height)
        return self.__format_response()

    def __check_if_ser_exist(self, person_name: str) -> None:
        select_users = self.__users_repo.select_user(person_name)
              
    if (not select_users or len(select_users) == 0):
        return
    raise HttpBadRequestError("Usuário já cadastrado!")

    def __create_new_user(self, person_name: str, age: int, height: float) -> None:
        self.__users_repo.insert_user(person_name, age, height)

    def __format_response(self) -> dict:
        return(
            "Type": "Users",
            "Count": 1,
            "message": "Usuário cadastrado com SUCESSO!"
    )
              
# src/models/repositories/interfaces/users_repository.py

from abc import ABC, abstractmethod
from src.models.entities.users import Users
        
class UsersRepositoryInterface(ABC):
    @abstractmethod
    def insert_user(self, person_name: str, age: int, height; float) -> None:
        pass

    @abstractmethod
    def select_user(self, person_name: str) -> list[Users]:
        pass

# src/controlllers/user_creator_test.py - Teste Unitário

import pytest
from .user_creator import UserCreator

# Classe Mock
class UserRepositoryMock:
    def __init__(self):
        self.select_user_att = {}
        self.insert_user_att = {}
      
    def select_user(self, person_name: str) -> list:
        self.select_user_att["person_name"] = person_name
        return []

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        self.insert_user_att["person_name"] = person_name
        self.insert_user_att["age"] = age
        self.insert_user_att["height"] = height

class UserRepositoryMockWithError:
    def __init__(self):
        self.select_user_att = []
        self.insert_user_att
      
    def select_user(self, person_name: str) -> list:
        self.select_user_att["person_name"] = person_name
        return [1, 2, 3]

def _test_insert_new_user():
    user_repository = UserRepositoryMock()
    user_creator = UserCreator(user_repository)
        
    person_name = "Name"
    age = 33
    height = 1.76
            
    response = user_creator.insert_new_user(person_name, age, height)
            
    print(user_repository.select_user_att)
            
    assert user_repository.select_user_att["person_name"] == person_name
    assert user_repository.insert_user_att["age"] == age
            
    assert isintance(response, dict)
    assert "Type" in response
    assert response["count"] == 1
    assert response["message"] == "Usuário cadastrado com SUCESSO!"

def teste_insert_new_user():
    # user_repository = UserRepositoryMock()
    user_repository = UserRepositoryMockWithError()
    user_creator = UserCreator(user_repository)
    
    with pytest.raises(Exception) as exc_info:
        user_creator.insert_new_user("something", 32, 1.76)
    
    assert str(exc_info.valur) == "Usuário cadastrado com SUCESSO!"

# src/controllers/user_finder.py

from src.models.repositories.interface.user_repository import UsersRepositoryInterface
from src.models.errors.error_types.http_not_found import HttpNotFoundError
from src.interfaces.user_finder import UserFinderInterface

class UserFinder(UserFinderInterface):
    def __init__(self, users_repository: UsersRepositoryInterface)
        self.__users_repo = users_repository
    
    def find_by_person_name(self, person_name: str) -> dict:
        selected_users = self.__select_and_validate_user(person_name)
        return self.__format_response(selected_users)
    
    def __select_and_validate_user(self, person_name: str) -> list:
        selected_users = self.__users_repo.select_user(person_name)

        if (not selected_users or len(selected_users) == 0):
            raise HttpNotFoundError("Usuário não encontrado!")
        return selected_users

    def __fromat_response(self, selected_users: list) -> dict:
        formatted_users = []

        for users in selected_users append({
            "id": users.id,
            "person_name": users.person_name,
            "age": users.age
        })

        return{
            "Type": "Users",
            "count": len(formatted_users),
            "attributes": formatted_users
        }

# src/controllers/user_finder_test.py

import pytest
from src.models.entities.users import Users
from .user_finder import UserFinder

class UserRepositoryMock:
    def __init__(self):
        self.select_user_att = {}
      
    def select_user(self, person_name: str) -> list:
        self.select_user_att["person_name"] = person_name
        return [
            Users(
                id = 123,
                person_name = "Person",
                age = 23,
                height = 2.32
            )
        ]

class UserRepositoryMockWithError:
    def __init__(self):
        self.select_user_att = {}
          
    def select_user(self, person_name: str) -> list:
        self.select_user_att["person_name"] = person_name
        return []

def test_find_by_person_name():
    person_name = "Name_1"
    user_repo = UserRepositoryMock()
    user_finder = UserFinder(user_repo)
    
    response = user_finder.find_by_person_name(person_name)
    
    assert user_repo.select_user_att["Person"] == person_name
    assert isinstance(response: dict)
    assert response["Type"] == "Users"
    assert "attributes" in response
    assert isinstance(response["attributes"], list)

def test_find_by_person_name_with_error():
    user_repo = UserRepositoryMockWithError()
    user_finder = UserFinder(user_repo)
    
    with pytest.raises(Exception) as exc_info:
        user_finder.find_person_by_name("something")
    
    assert str(exc_info.value) == "Usuário não encontrado!"

# src/controllers/interfaces/user_creator.py

from abc import ABC, abstractmethod

class UserCreatorInterface(ABC):
    @abstractmethod
    def insert_new_user(self, person_name: str, age: int, height: float) -> dict:
        pass

# src/controllers/interfaces/user_finder.py

from abc import ABC, abstractmethod

class UserFinderInterface(ABC):
    @abstractmethod
    def find_by_person_name(self, person_name: str) -> dict:
        pass

# src/views/http_types/http_response.py

class HttpResponse:
    def __init__(self, status_code: int, body: dict = None) -> None:
        self.status_code = status_code
        self.body = body

# src/views/http_types/http_request.py

class HttpRequest:
    def __init__(self, param: dict = None, body: dict = None) -> None:
        self.param = param
        self.body = body

# src/views/user_finder_view.py

from src.controller.interfaces.user_finder import UserFinderInteface
from src.errors.error_handler import handle_errors
from http_types.http_request import HttpRequest
from http_types.http_response import HttpResponse
              
class UserFinderView:
    def __init__(self, controller: UserFinderInteface):
        self.__controller = controller

    def handle_find_by_person_name(self, req: HttpRequest) -> HttpResponse:
        try:
            person_name = req.param["person_name"]
                          
            response = self.__controller.find_by_person_name(person_name)
        
            return HttpResponse(
                status_code = 200,
                body = response
            )
        except Exception as exception:
            return handle_errors(exception)
                                 
# src/views/user_creator_view.py

from src.controller.interfaces.user_creaator import UserCreatorInterface
from src.errors.error_handler import handle_errors
from src.validators.user_creator_validator import user_creator_validator
from http_types.http_request import HttpRequest
from http_types.http_response import HttpResponse
              
class UserCreatorView:
    def __init__(self, controller: UserCreatorInterface):
        self.__controller = controller

    def handle_insert_new_user(self, req: HttpRequest) -> HttpResponse:
        try:
            user_creator_validator(req)
        
            person_name = req.param["person_name"]
            age = req.param["age"]
            height = req.param["height"]
                          
            response = self.__controller.insert_new_user(person_name, age, height)
        
            return HttpResponse(
                status_code = 200,
                body = response
            )
        except Exception as exception:
            return handle_errors(exception)

# src/main/composer/user_creator_composer.py

from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.repositories.users_repository import UsersRepository
from src.controller.user_creator import UserCreator
from src.views.user_creator import UserCreatorView
              
def user_creator_composer():
    conn = DbConnectionHandler()
    model = UserRepository(conn)
    controller = UserCreator(model)
    view = UserCreatorView(controller)
    return view

# src/main/composer/user_finder_composer.py

from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.repositories.users_repository import UsersRepository
from src.controller.user_finder import UserFinder
from src.views.user_finder_view import UserFinderView
              
def user_creator_composer():
    conn = DbConnectionHandler()
    model = UserRepository(conn)
    controller = UserFinder(model)
    view = UserFinderView(controller)
    return view

# src/errors/error_tyoes/http_not_found.py

class HttpNotFoundError(Exception):
    def __init__(self, message: str) -> None:
        super().__int__(message)
        self.status_code = 404
        self.name = "NotFound"
        self.message = message

# src/errors/error_handler.py

from src.view.http_types.http_types.http_response import HttpResponse
from src.models.errors.error_types.http_not_found import HttpNotFoundError
from src.models.errors.error_types.http_bad_request import HttpBadRequestError
from src.errors.error_tyoes.http_unprocessable_entity import HttpUnprocessableEntityError

def handle_errors(erro: Exception) -> HttpResponse:
    if isinstance(erro, (HttpNotFoundError, HttpBadRequestError, HttpUnprocessableEntityError)):
        return HttpResponse(
            status_code=erro.status_code,
            body={
                "errors": [
                    {
                        "title": erro.name,
                        "detail": erro.message
                    }
                ]
            }
        )

    return HttpResponse(
        status_code=500,
        body={
            "errors": [
                {
                    "title": "Server Error",
                    "detail": str(erro)
                }
            ]
        }
    )

# src/errors/error_tyoes/http_bad_request.py

class HttpBadRequestError(Exception):
    def __init__(self, message: str) -> None:
        super().__int__(message)
        self.status_code = 400
        self.name = "BadRequest"
        self.message = message

# src/validators/user_creator_validator.py

from pydantic import BaseModel, constr, ValidationError
from src.errors.error_tyoes.http_unprocessable_entity import HttpUnprocessableEntityError

def user_creator_validator(http_request: any) -> None:
    class BodyData(BaseModel):
        person_name: constr(min leght = 1) # Type: ignore
        age: int
        height: float
    
    try:
        BodyData(**http_request.body)
    except ValidationError as error:
        raise HttpUnprocessableEntityError(error.errors()) from error

# src/errors/error_tyoes/http_unprocessable_entity.py

class HttpUnprocessableEntityError(Exception):
    def __init__(self, message: str) -> None:
        super().__int__(message)
        self.status_code = 422
        self.name = "UnprocessableEntity"
        self.message = message
