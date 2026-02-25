from fastapi import APIRouter, Depends, status
from api.schemas.orders_schema import OrderCreateRequest, OrderUpdateRequest, OrdersEnvelope
from errors.error_handler import handle_errors
from api.dependencies.order_container import get_order_creator, get_order_finder, get_order_updater, get_order_deleter


router = APIRouter(tags=["orders"])

# POST
@router.post("/clients/{client_id}/orders", status_code=status.HTTP_201_CREATED, response_model=OrdersEnvelope)
def create_order(
    client_id: int,
    body: OrderCreateRequest,
    use_case=Depends(get_order_creator),
):

    try:
        return use_case.create(
            client_id=client_id,
            description=body.description,
            payment_type=body.order_payment_type,   
            order_deadline=body.order_deadline,
            paid=body.order_status,
            value=body.order_value,
        )
    except Exception as erro:
        handle_errors(erro)
    

# GET
@router.get("/clients/{client_id}/orders", response_model=OrdersEnvelope)
def list_orders_by_client(
    client_id: int,
    finder=Depends(get_order_finder),
):
    try:
        return finder.find(client_id)
    except Exception as erro:
        handle_errors(erro)

# UPDATE
@router.patch("/orders/{order_id}", response_model=OrdersEnvelope)
def update_order(
    order_id: int,
    body: OrderUpdateRequest,
    use_case=Depends(get_order_updater),
):
    try:
        return use_case.update(
            order_id=order_id,
            new_description=body.new_description,
        )
    except Exception as erro:
        handle_errors(erro)

# DELETE
@router.delete("/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int,use_case=Depends(get_order_deleter),):
    try:
       use_case.delete(order_id)
    except Exception as erro:
        handle_errors(erro)