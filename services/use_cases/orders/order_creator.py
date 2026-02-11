from domain.interfaces.orders.order_creator import OrderCreatorInterface
from domain.ports.orders_repository import OrdersRepositoryInterface
from domain.enums.payment_type_enum import PaymentType
from datetime import date

class OrderCreator(OrderCreatorInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface):
        self.__orders_repository = orders_repository

    def create(self, client_id: int, description: str | None, payment_type: PaymentType, order_deadline: date, paid: bool=False):  
        self.__validate_client_id(client_id)
        self.__validate_description(description)
        self.__validate_payment_type(payment_type)
        self.__validate_order_deadline(order_deadline)
        self.__validate_paid(paid)

        self.__create_client(client_id, description, payment_type, order_deadline, paid)    

    @classmethod
    def __validate_client_id(cls, client_id: int):
        if client_id <= 0:
            raise ValueError("Erro, valor abaixo ou igual a zero não são permitidos")
    
    
    @classmethod
    def __validate_description(cls, description: str) -> None:
        if len(description.strip()) < 3:
            raise Exception("Descrição muito pequena")
        
        
    def __validate_payment_type(self, payment_type: str) -> None:
        if not payment_type.isalpha():
            raise TypeError("Erro, aceitamos apenas valores válidos: PIX, Cartão e Dinheiro")

        if isinstance(payment_type, str):
            tratado = payment_type.strip().upper()

            valores_validos = {enum.value for enum in PaymentType}
            if tratado not in valores_validos:
                raise ValueError("Valor inválido")
        else:   
            return PaymentType(tratado)
        
    @classmethod
    def __validate_order_deadline(cls, order_deadline: date) -> None:
        if order_deadline < date.today():
            raise Exception("Erro, o prazo não pode ser no passado")
        
    @classmethod
    def __validate_paid(cls, paid: bool = False) -> None:
        if paid == 1:
            return True
        if paid == 0:
            return False
        
        raise Exception("Erro, valor inválido para um boolean")
    
    def __create_client(self, client_id: int, description: str | None, payment_type: PaymentType, order_deadline: date, paid: bool=False):
        self.__orders_repository.insert_order(client_id, description, payment_type, order_deadline, paid)

        

        