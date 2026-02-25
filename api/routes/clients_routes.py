from fastapi import APIRouter, Depends, status
from api.dependencies.client_container import get_client_finder, get_client_creator, get_client_updater, get_client_deleter
from api.schemas.clients_schema import ClientsCreateRequest, ClientUpdatePhoneRequest, ClientEnvelope
from errors.error_handler import handle_errors

router = APIRouter(prefix="/clients" , tags=["clients"])

# GET
@router.get("", response_model=ClientEnvelope)
def find_clients(name: str, finder=Depends(get_client_finder)):
    try:
        return finder.find(name)
    except Exception as erro:
        handle_errors(erro)

# POST
@router.post("", status_code=status.HTTP_201_CREATED, response_model=ClientEnvelope)
def create_client(body: ClientsCreateRequest, use_case=Depends(get_client_creator)):
    try:
       return use_case.create(body.name, body.last_name, body.phone) 
    except Exception as erro:
        handle_errors(erro)

# UPDATE
@router.patch("/{client_id}", response_model=ClientEnvelope)
def update_client_phone(client_id: int, body: ClientUpdatePhoneRequest, use_case=Depends(get_client_updater)):
    try:
        return use_case.update(client_id, body.phone)
    except Exception as erro:
        handle_errors(erro)

# DELETE
@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_client(client_id: int, use_case=Depends(get_client_deleter)):
    try:
        use_case.delete(client_id)
    except Exception as erro:
        handle_errors(erro)