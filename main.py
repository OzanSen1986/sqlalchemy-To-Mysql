import os
from contextlib import contextmanager
from sqlalchemy import insert, Select, cast, func, and_, or_, desc
from dotenv import load_dotenv
from typing import Optional
from models import Base, User, Address
from database import engine, get_db

load_dotenv()
                       
Base.metadata.create_all(engine)

#Utility functions
def get_user_by_name(name:str) -> User:
    with get_db() as session:
        query = session.execute(Select(User).where(User.name == name))
        result = query.scalars().first()
        return result


def get_user_id(name: str) -> int:
    with get_db() as session:
        query = session.execute(Select(User.id).where(User.name == name))
        result = query.scalars().first()
        return result

def confirm_action(prompt: str) -> bool:
    return input(f"{prompt} (yes/no):").strip().lower() == "yes"

#CRUD functions
def add_user() -> User:
    name = input("Enter the name of the user: ")
    fullname = input("Enter the full name of the user: ")
    if get_user_by_name(name):
        print(f'User already exists: {name}')
        return
    try:
        with get_db() as session:
            session.add(User(name=name, fullname=fullname))
            session.commit()
            print(f'User: {name} added!')
    except Exception:
        session.rollback()
        print('ERROR occured')

def add_adress() -> Address:
    name = input('Enter the name of the user to add adress information: ')
    user = get_user_by_name(name)

    if not user:
        print('No user found with that name')
        return
    
    email= input('Enter email adress: ')
    UserID= user.id

    with get_db() as session:
        session.add(Address(email_address=email, user_id=UserID))
    session.commit()
    print(f'Added to the database: {email}:{UserID}')

def query_users() -> list[User]:
    with get_db() as session:
        for user in session.execute(Select(User)).scalars().all():
            print(f"ID:{user.id}, Name:{user.name}, FullName:{user.fullname}")

def query_addresses() -> list[Address]:
    name = input('Enter the name to search: ')
    with get_db() as session:
        user = session.query(User).filter_by(name=name).first()

    if not user:
        print('There was no user with that name')
        return
    
    if not user.addresses:
        print('No adresses')
        return

    for address in user.addresses:
        print(f"ID:{address.id}, Email Adress:{address.email_address}, User ID:{address.user_id}")

def update_user() -> None:
    name = input('Enter the name of the user you want to update: ')
    user = get_user_by_name(name)
    if not user:
        print('There is no user with that name.')
        return
    
    user.name = input('Enter a new name for the user: ') or user.name
    user.fullname = input('Enter a fullname for the user: ') or user.fullname

    with get_db() as session:
        session.commit()
    print('User has been updated!')
    
def delete_user() -> None:
    name = input('Enter the name of the user to be deleted: ')
    user = get_user_by_name(name)
    if not user:
        print('There is no user with that name.')
        return
    
    if confirm_action(f"are you sure you want to delete :{user.name}?"):
        with get_db() as session:
            session.delete(user)
            session.commit()
        print(f"User has been deleted.")

def delete_address() -> None:
    name= input('Enter the name of the user related to the addresses: ')
    user = get_user_by_name(name)
    
    for address in user.addresses:
        print(f"Address ID: {address.id}, Email: {address.email_address}")

    address_id = input('Enter the id of the Address to delete: ')
    address = next((t for t in user.addresses if str(t.id) == address_id), None)

    if confirm_action(f"are you sure you want to delete :{address.id}?"):
        with get_db() as session:
            session.delete(address)
            session.commit()
            print('Task has been deleted.')


def main():
        actions = {
            "1": add_user,
            "2": add_adress,
            "3": query_users,
            "4": query_addresses,
            "5": update_user,
            "6": delete_user,
            "7": delete_address,
        }
        while True:
            print("\nOptions:\n1. Add User\n2. Add Address\n3. Query Users\n4. Query Addresses\n5. Update User\n6. Delete User\n7. Delete Task\n8. Exit")
            choice = input('Enter an option: ')
            if choice == "8":
                print('GoodBye')
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("That's not an option.")

if __name__ == '__main__':
    main()















