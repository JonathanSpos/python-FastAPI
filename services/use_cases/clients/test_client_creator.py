import pytest

from services.use_cases.clients.client_creator import ClientCreator 
from infra.db.tests.clients_repository import ClientsRepositorySpy


def test_client_creator_success_calls_repository():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    use_case.create("Maikon", "Sposito", "11999999999")

    assert repo.insert_client_attributes["name"] == "Maikon"
    assert repo.insert_client_attributes["last_name"] == "Sposito"
    assert repo.insert_client_attributes["phone"] == "11999999999"


def test_client_creator_invalid_name_not_alpha_raises_type_error():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    with pytest.raises(TypeError):
        use_case.create("Mai123", "Sposito", "11999999999")

    assert repo.insert_client_attributes == {}


def test_client_creator_name_too_long_raises_exception():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    with pytest.raises(Exception):
        use_case.create("A" * 19, "Sposito", "11999999999")

    assert repo.insert_client_attributes == {}


def test_client_creator_invalid_last_name_not_alpha_raises_type_error():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    with pytest.raises(TypeError):
        use_case.create("Maikon", "Spo123", "11999999999")

    assert repo.insert_client_attributes == {}


def test_client_creator_last_name_too_long_raises_exception():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    with pytest.raises(Exception):
        use_case.create("Maikon", "B" * 19, "11999999999")

    assert repo.insert_client_attributes == {}


def test_client_creator_phone_not_digit_raises_type_error():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    with pytest.raises(TypeError):
        use_case.create("Maikon", "Sposito", "11AAAA99999")

    assert repo.insert_client_attributes == {}


def test_client_creator_phone_wrong_length_raises_exception():
    repo = ClientsRepositorySpy()
    use_case = ClientCreator(repo)

    with pytest.raises(Exception):
        use_case.create("Maikon", "Sposito", "1199999999")  # 10 dígitos

    assert repo.insert_client_attributes == {}