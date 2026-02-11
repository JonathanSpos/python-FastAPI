import pytest

from services.use_cases.clients.client_deleter import ClientDeleter  
from infra.db.tests.clients_repository import ClientsRepositorySpy


def test_client_deleter_success_calls_repository():
    repo = ClientsRepositorySpy()
    use_case = ClientDeleter(repo)

    use_case.delete(1)

    assert repo.delete_client_attributes["id"] == 1


def test_client_deleter_invalid_id_raises_exception():
    repo = ClientsRepositorySpy()
    use_case = ClientDeleter(repo)

    with pytest.raises(Exception):
        use_case.delete(0)

    assert repo.delete_client_attributes == {}