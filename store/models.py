from datetime import datetime
from decimal import Decimal
from django.contrib.auth.hashers import make_password, check_password
from mongoengine import Document, EmbeddedDocument, fields


class StoreUser(Document):
    username = fields.StringField(required=True, unique=True)
    email = fields.EmailField(required=False)
    password = fields.StringField(required=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'users', 'indexes': ['username']}

    def set_password(self, raw_password: str):
        self.password = make_password(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password(raw_password, self.password)

    @property
    def is_authenticated(self):
        return True


class Product(Document):
    title = fields.StringField(required=True, max_length=200)
    description = fields.StringField()
    price = fields.DecimalField(precision=2, force_string=True)
    image = fields.StringField()
    created_at = fields.DateTimeField(default=datetime.utcnow)

    meta = {'collection': 'products', 'indexes': ['title']}

    @property
    def price_decimal(self) -> Decimal:
        return Decimal(str(self.price or 0))

    @property
    def pk_str(self) -> str:
        return str(self.id)


class OrderItem(EmbeddedDocument):
    product = fields.ReferenceField(Product, required=True)
    quantity = fields.IntField(default=1, min_value=1)

    @property
    def subtotal(self) -> Decimal:
        price = self.product.price_decimal if self.product else Decimal('0')
        return price * self.quantity


class Order(Document):
    user = fields.ReferenceField(StoreUser, null=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    paid = fields.BooleanField(default=False)
    items = fields.EmbeddedDocumentListField(OrderItem)

    meta = {'collection': 'orders'}

    @property
    def total(self) -> Decimal:
        return sum((item.subtotal for item in self.items), Decimal('0'))
