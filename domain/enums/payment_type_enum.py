from enum import Enum

class PaymentType(str, Enum):
    PIX = "PIX"
    CARTAO = "CARTÃO"
    DINHEIRO = "DINHEIRO"