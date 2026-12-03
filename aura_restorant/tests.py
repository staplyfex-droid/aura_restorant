from django.test import TestCase
from .models import Accounts, Menu, Order, Category, OrderItem, Review
from .cart import Cart
from .forms import AccountUpdateForm, ReviewForm, CartAddForm, OrderForm, UserRegistrationForm
from django.contrib.auth import get_user_model
from decimal import Decimal


User = get_user_model()
APPROVED = 'is_approved'
PASSWORD = 'password123'
def make_user(username='name', email= None):
    user = User.objects.create_user(username=username, email=email or f"{username}@example.com", password=PASSWORD)
    account = Accounts.objects.create(user=user, name = username, secondname = 'test', description = '')
    return user, account

def make_dish(**kwargs):
    category = kwargs.pop('category', None) or Category.objects.create(name='Test Category')
    data = dict(
        category = category,
        name = 'name',
        description = 'description',
        ingredients = 'ingredients',
        price = Decimal('101.00'),
        weight = '100',
        is_available = True,
    )
    data.update(kwargs)
    return Menu.objects.create(**data)

def make_order(account, address='address1'):
    return Order.objects.create(user = account, address = address, phone = '+380123456789', payment_method = 'cash')

class MenuModelCrudTest(TestCase):
    def test_create_end_read(self):
        dish = make_dish(name = 'name2')
        found = Menu.objects.get(pk=dish.pk)
        self.assertEqual(found.name, 'name2')
        self.assertEqual(found.price, Decimal('101.00'))
        self.assertTrue(found.is_available)

    def test_update(self):
        dish = make_dish()
        dish.price = Decimal('200.00')
        dish.save()
        dish.refresh_from_db()
        self.assertEqual(dish.price, Decimal('200.00'))

    def test_delete(self):
        dish = make_dish()
        dish.delete()
        self.assertEqual(Menu.objects.count(), 0)

    def test_delete_category_dishes(self):
        dish = make_dish()
        dish.category.delete()
        self.assertEqual(Menu.objects.count(), 0)

class ModelMethodTest(TestCase):
    def test_ingredients_list(self):
        dish = make_dish(ingredients='курка, сир, салат')
        self.assertEqual(dish.ingredients_list(), ['курка', 'сир', 'салат'])

    def test_ingredients_list_empty(self):
        dish = make_dish(ingredients='')
        self.assertEqual(dish.ingredients_list(), [])

    def test_ingredients_list_ignore_empty_items(self):
        dish = make_dish(ingredients='курка,, , сир')
        self.assertEqual(dish.ingredients_list(), ['курка', 'сир'])

    def test_total_order_empty(self):
        _, account = make_user()
        self.assertEqual(make_order(account).total(), 0)

class UserRegistrationTest(TestCase):
    def valid_data(self, **extra):
        data = {'username': 'username1', 'email': '123@gmail.com', 'name': 'name1', 'secondname': 'secodname1', 'password1': PASSWORD, 'password2': PASSWORD}
        data.update(extra)
        return data

    def test_valid(self):
        self.assertTrue(UserRegistrationForm(data=self.valid_data()).is_valid())

