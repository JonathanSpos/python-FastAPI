import pytest

from services.use_cases.clients.client_updater import ClientUpdater  
from infra.db.tests.clients_repository import ClientsRepositorySpy


def test_client_updater_success_calls_repository():
    repo = ClientsRepositorySpy()
    use_case = ClientUpdater(repo)

    use_case.update(1, "11988887777")

    assert repo.update_client_attributes["id"] == 1
    assert repo.update_client_attributes["phone"] == "11988887777"


def test_client_updater_invalid_id_raises_value_error():
    repo = ClientsRepositorySpy()
    use_case = ClientUpdater(repo)

    with pytest.raises(ValueError):
        use_case.update(0, "11988887777")

    assert repo.update_client_attributes == {}


def test_client_updater_phone_not_digit_raises_type_error():
    repo = ClientsRepositorySpy()
    use_case = ClientUpdater(repo)

    with pytest.raises(TypeError):
        use_case.update(1, "11AAAA77777")

    assert repo.update_client_attributes == {}


def test_client_updater_phone_wrong_length_raises_exception():
    repo = ClientsRepositorySpy()
    use_case = ClientUpdater(repo)

    with pytest.raises(Exception):
        use_case.update(1, "1198888777")  # 10 dígitos

    assert repo.update_client_attributes == {}