from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pathlib import Path

class DBConnectionHandler:

    def __init__(self) -> None:
        self.__connection_string = self.__build_connection_string()
        self.__engine = self.__create_database_engine()
        self.session = None

    def __build_connection_string(self) -> str:
        base_path = Path.home() / "Documents" / "CadastroClientes"
        base_path.mkdir(parents=True, exist_ok=True)

        db_path = base_path / "bancoteste.db"
        return f"sqlite:///{db_path}"
    
    def __create_database_engine(self):
        engine = create_engine(self.__connection_string)
        return engine

    def get_engine(self):
        return self.__engine

    def __enter__(self):
        session_make = sessionmaker(bind=self.__engine)
        self.session = session_make()
        print("Banco conectado com sucesso")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.session.close()
