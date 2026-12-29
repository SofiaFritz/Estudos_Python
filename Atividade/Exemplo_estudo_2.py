# settings.json

{
    "file.exclude": {
        "**/*.pyc": {"when": "$(basename).py)"},
        "**/__pycache__pycache ": true,
        "**/*.pytest_cache": true,
    }
}

# git init

# .gitignore

**/__pycache__
.pytest_cache
venv

# git status
# git add.

# src/main/process_handler.py

from src.view.first_view import introduction_page
from src.constructor.song_register_constructor import song_register_process
from src.constructor.playlist_creator_constructor import playlist_creator_process

def start() -> None:
    while True:
        
        command = introduction_page()
        
        if command == '1':
            song_register_process()
        elif command == '2':
            playlist_creator_process()
        elif command == '5':
            exit()
        else print("\n Comando não encontrado, tente novamente! \n\n")
        
# run.py

from src.main.process_handler import start

if _name__ == "__main__":
    start()
    
# python3 run.py

# src/view/first_view.py

def introduction_page() -> str:
    message = '''
        Sistema Musical
    
    * Cadastrar Música - 1
    * Criar Playlist - 2
    * Sair - 5
    
    '''
    
    print(message)
    
    command = input("Comando: ")
    
    return command
    
# src/view/song_register_view.py

import os

class SongRegisterView:
    def egistry_song_initial(self) -> dict:
        self.__clear()
        print("Implementar Nova Música \n\n")
        
        title = input("Determine o nome da música: ")
        artist = input("Determine o nome do artista: ")
        year =  input("Determmine o ano de publicação: ")
        
        new_song_informations = {
            "title": title,
            "artist": artist,
            "year": year
        }
        
        return new_song_informations
        
    def registry_song_sucess(self, controller_response: dict) -> None:
        self.__clear()
        
        message = '''
        Música Cadastrada com Sucesso!
        
        * Título: {}
        * Quantidade: {}
        
        '''.format(
            controller_response["attributes"]["tittle"],
            controller_response["count"]
        )
        
        print(message)
        
    def registry_song_fail(self. controller_response: dict) -> None
        self.__clear()
        
        message = '''
        Falha ao registrar música
        
        * Erro: {}
        
        '''.format(
            controller_response["error"]
        )
        
        print(message)
        
    def __clear(self):
        os.system("cls||clear")
        
# src/main/contructor/song_register_constructor.py

from src.view.song_register_view from SongRegisterView
from src.controllers.song_register_controller import SongRegisterController

def song_register_process():
    song_register_view = SongRegisterView()
    song_register_controller = SongRegisterController()
    
    new_song_information = song_register_view.registry_song_initial()
    song_register_controller.insert(new_song_information)
    
    if response["success"]:
        song_register_view.registry_song_success(response)
    else:
        song_register_view.registry_song_fail(response)
    
# src/main/controllers/song_register_controllers.py

from src.models.entities.music import Music
from src.models.repositories.music_repository import musics_repository

class SongRegisterController:
    def insert(self, new_song_informations: dict) -> dict:
        try: 
            self.__verify_songs_infos(new_song_information)
            self.__verify_if_song_already_registered(new_song_information)
            self.__insert_song(new_song_information)
            return self.__format_response(new_song_information)
        except Exception as exception:
            return self.__format_error_response(exception)
        
    def __erify_songs_infos(self, new_song_information: dict) -> None:
        if len(new_song_information ["title"]) > 100:
            raise Exception("Título de música com mais de 100 caracteres")
            
        year = int(new_song_information ["year"])
        
        if year >= 2026:
            raise Exception("Ano de música inválido"!)
        
    def __verify_if_song_already_registered(self, new_song_information: dict) -> None:
      new_song_title = new_song_informations["title"]
      search_reponse = music_repository.find_music(new_song_title)

      if search_response is not None:
        raise Exception("Música já cadastrada!")
       
    def __insert_song(self, new_song_information: dict) -> None:
        new_music = Music(
          title = new_song_information["title"]
          artist = new_song_information["artist"]
          year = int(new_song_information["year"])
        )
        
    def __format_response(self, new_song_information: dict) -> dict:
        return {
            "success": True,
            "count": 1,
            "attributes": {
                "tittle": new_song_information{"tittle"]
            }
        }
        
    def __format_error_response(self, err: Exception) -> dict:
        return {
            "success": False,
            "error": str(exception)
        }

# src/models/entities/music.py

class Music:
  def __init__(self, tittle: str, artist: str, year: int):
    self.tittle = tittle
    self.artist = artist
    self.year = year

# src/models/repositories/music_repository.py

from src.models.entities.music import Music

class MusicRepository
  def __init__(self)
    self.__music_list = []

def insert_music(self, music: Music) -> None:
  self.__music_list.append(music)

def find_music(self, music_title: str) -> Music:
  for music in sekf.__music_list:
    if music.title == music_title:
      return music

def get_all_songs(self) -> list:
  return self.__music_list

musics_repository = __MusicRepository()

# src/controllers/playlist_creator_cpntroller.py

from src.models.repositories.musics_repository import musics_repository

class PlaulisrCreatorController:
  def create_playlist(self) -> dict:
    try:
      musics = self.__get_all_musics_and_verify()
      playlist = self.__create_playlist(musics)
      return serlf.__format_response(playlist)
    except Exception as exception:
      return self.__format_error_response(exception)

def __get_all_musics_and_verify(self) -> list:
  musics = musics_repository.get_all_songs()

  if musics == []:
    raise Exception("Nenhuma música registrada!")
  return musics

def __create_playlist(self, musics: list) -> List:
  random.shuffle(musics)
  return musics

def __format_response(self, playlist: list) -> dict:
  return{
    "success": True,
    "playlist": playlist
  }

def __format_error_response(self, err: Exception) -> dict:
  return{
    "success": False,
    "error": str(err)
  }

# src/view/playlist_creator_view.py

import os

class playlistCreatorView:
  def playlist_creator_success (self, controller_response) -> None:
    self.__clear()
    
    print("Playlist criada com sucesso! \n\n")

    for music in controller_response["playlist"]:
      message = '''
        Nome da Música: {}
        Artista: {]
        Ano de Publicação: {}

      '''.format(
        music.title,
        music.artist,
        music.year
      )

      print(message)

  def playlist_creator_fail(self, controller_response) -> None:
    self.__clear()

    message= '''
      Erro na criação de playlist:

      * Erro: {}
    '''.format(
      controller_response["error"]
    )
    
    print(message)

  def __clear(self):
    os.system("cls||clear")

# src/main/constructor/playlist_creator_constructor.py

from src.view.playlist_creator_view import PlaylistCreatorView
from src.controllers.playlist_creator_controller import PlaylistCreatorController

def playlist_creator_process():
  playlist_creator_view = PlaylistCreatorView()
  playlist_creator_controller = PlaylistCreatorController()

  response = playlist_creator_controller.create_playlist()

  if response["success"]:
    playlist_creator_view.playlist_creator_sucess(reponse)
  else
    playlist_creator_view.playlist_creator_fail(response)
