from services.use_cases.orders.order_creator import OrderCreator
from infra.db.tests.orders_repository import OrdersRepositorySpy
from services.use_cases.orders.order_updater import OrderUpdater
from datetime import date, timedelta


repo = OrdersRepositorySpy()
test = OrderCreator(repo)
teste = OrderUpdater(repo)
client_id = 1
description = 'Cor: rosa'
payment = 'PIX'
deadline = date.today() + timedelta(days=2)
paid = 0

test.create(client_id, description, payment, deadline, paid)
print(teste.validate_order_deadline(deadline))