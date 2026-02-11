from infra.db.tests.clients_repository import ClientsRepositorySpy
from .client_finder import ClientFinder

def test_find():
    first_name = 'meunome'
    
    repo = ClientsRepositorySpy()
    client_finder = ClientFinder(repo)

    response = client_finder.find(first_name)

    assert repo.select_client_attributes["name"] == first_name

    assert response["type"] == "Clients"
    assert response["count"] == len(response["attributes"])
    assert response["attributes"] != ['']

    print(response)

def test_find_error_in_valid_name():
    first_name = 'meu nome'
    
    repo = ClientsRepositorySpy()
    client_finder = ClientFinder(repo)

    try:
        response = client_finder.find(first_name)
        assert False
    except Exception as exception:
        assert str(exception) == 'Nome inválido para a busca'

def test_find_error_in_too_long_name():
    first_name = 'meunomeasdjkodeeaskje'
    
    repo = ClientsRepositorySpy()
    client_finder = ClientFinder(repo)

    try:
        response = client_finder.find(first_name)
        assert False
    except Exception as exception:
        assert str(exception) == 'Nome muito grande para a busca'

def test_find_error_client_not_found():
    class ClientsRepositoryError(ClientsRepositorySpy):
        def select_client(self, first_name):
            return []

    first_name = 'meunome'
    
    repo = ClientsRepositoryError()
    client_finder = ClientFinder(repo)

    try:
        response = client_finder.find(first_name)
        assert False
    except Exception as exception:
        assert str(exception) == 'Cliente não encontrado'