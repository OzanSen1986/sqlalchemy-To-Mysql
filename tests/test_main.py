from main import get_user_by_name, get_user_id, add_user
from models import User, Address
from database import session
import pytest
from datetime import datetime, date


# These are testing scripts to test all functions in main module:

def test_get_user_by_name() -> User:
    assert get_user_by_name('Alice').first_name == 'Alice'
    assert get_user_by_name('Alice').last_name == 'Wonderland'
    assert get_user_by_name('Alice').disability == True
    assert get_user_by_name('Alice').country == "USA"
    assert get_user_by_name('Alice').state== "Texas"
    assert get_user_by_name('Alice').years_of_experience== 6


def test_get_user_by_id() -> User:
    assert get_user_id('Pedro') == 2
    assert get_user_id('William') == 3
    assert get_user_id('Alice') == 4


def test_add_user() -> User:
    
    user = User(
        first_name='Fidel',
        last_name='Castro',
        gender = 'Male',
        disability= False,
        years_of_experience = 35,
        salary = 156500.00, 
        identity_no='41356724560',
        country = 'Cuba',
        state = 'Havana',
        postCode = 92234,
        join_date = '1989-02-12'
        )

    assert user.first_name == 'Fidel'
    assert user.last_name == 'Castro'
    assert user.gender == 'Male'
    assert user.disability == False
    assert user.identity_no == '41356724560'
    assert datetime.strptime(user.join_date, '%Y-%m-%d').date() == date(1989, 2, 12)
    
    
    
