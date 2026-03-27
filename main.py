import os
from contextlib import contextmanager
from sqlalchemy import insert, Select, cast, func, and_, or_, desc
from dotenv import load_dotenv
from typing import Optional
from datetime import datetime, timezone
from models import Base, User, Address
from database import engine, session

load_dotenv()

#Base.metadata.drop_all(engine)
Base.metadata.create_all(engine, checkfirst=True)

#Utility functions
def get_user_by_name(name:str) -> User:
        query = session.execute(Select(User).where(User.first_name == name))
        result = query.scalars().first()
        return result


def get_user_id(name: str) -> int:
        query = session.execute(Select(User.id).where(User.first_name == name))
        result = query.scalars().first()
        return result

def confirm_action(prompt: str) -> bool:
    return input(f"{prompt} (yes/no):").strip().lower() == "yes"

#CRUD operations to perform db tasks:
def add_user() -> User:
    first_name = input("Enter the first name of the user: ").strip()
    last_name = input("Enter the last name of the user: ").strip()
    gender = input("Enter gender info (Male/Female): ").strip()
    disability = bool(input("Enter disability info (True/False): ").strip())
    years_of_experience = int(input("Enter years of experience): ").strip())
    salary= float(input("Enter salary amount: ").strip())
    identity_no = int(input("Enter identity number of the user if exists: ").strip())
    country = input('Enter the country value or accept default - USA: ').strip() or ""
    state = input('Enter the state value or accept default - Texas: ').strip() or ""
    postCode = input('Enter the PostCode Info or accept default: ').strip() or 9999
    joindate = input('Enter date in iso-format: (YYYY-MM-DD): ').strip()

    if get_user_by_name(first_name):
        print(f'User already exists: {first_name}')
        return
    
    if not country:
        country = "United States of America"

    if not state:
        state = "Texas"

    if not postCode or postCode == "":
        postCode = 9999

    if joindate:
        joindate = datetime.strptime(joindate,'%Y-%m-%d')

    try:
        session.add(
            User(
                first_name=first_name,
                last_name=last_name,
                gender = gender,
                disability= disability,
                years_of_experience = years_of_experience,
                salary = salary, 
                identity_no=identity_no,
                country = country,
                state = state,
                postCode = int(postCode),
                join_date = joindate 
                ))
        session.commit()
        print(f'User: {first_name}-{last_name}-{gender}-{disability}-{years_of_experience}-{salary}-{identity_no}-{country}-{state}-{postCode}-{joindate} added on {datetime.now()}!')
    except Exception as e:
        session.rollback()
        print(f'ERROR occured: {e}')

def add_address() -> Address:

    name = input('Enter the name of the user to add address information: ')
    user = get_user_by_name(name)

    if not user:
        print('No user found with that name')
        return

    email= input('Enter email address: ').strip()
    UserID= user.id
    is_secured = bool(input('Enter security info: (True/False): ').strip())
    api_key = input('Enter api_key: ').strip()
    host_name = input('Enter host_name: ').strip()
    port = input('Enter port: ').strip()
    active_user = bool(input('is active user: (True/False): ').strip())
    acceptance_date = input('Enter acceptance date in ISO-Format: (YYYY-MM-DD): ').strip()


    if acceptance_date:
        acceptance_date = datetime.strptime(acceptance_date,'%Y-%m-%d')
    
    if not api_key:
        api_key = "asd56-js45js-kay56sgn-23ll34-34annabc"
    
    if not host_name:
        host_name = "localhost"
    
    if not port:
        port = 3306
    else:
        port = int(port)

    session.add(
        Address(
            email_address=email,
            user_id=UserID,
            is_secured=is_secured,
            api_key=api_key,
            hostname=host_name,
            port=port,
            active_user=active_user,
            acceptance_date=acceptance_date
            ))
    session.commit()
    print(f'Added to the database: {email}:{UserID} on {datetime.now()}!')

def query_users() -> list[User]:
    for user in session.execute(Select(User)).scalars().all():
        print(f"ID:{user.id}, FirstName:{user.first_name}, LastName:{user.last_name},Identity_No:{user.identity_no}, Country:{user.country}, Disability: {user.disability}")

def query_addresses_by_name() -> list[Address]:
    name = input('Enter the name to search: ').strip()

    user = session.execute(Select(User).where(User.first_name == name)).scalars().first()

    if not user:
        print('There was no user with that name')
        return

    if not user.addresses:
        print('No addresses')
        return

    for address in user.addresses:
        print(f"ID:{address.id}, Email Adress:{address.email_address}, User ID:{address.user_id}")

def query_addresses_all() -> list[Address]:
    users = session.execute(Select(User)).scalars().all()

    for user in users:
        for address in user.addresses:
            print(f"ID:{address.id}, Email Adress:{address.email_address}, User ID:{address.user_id}")


def update_user() -> None:
    name = input('Enter the name of the user you want to update: ').strip()
    user = get_user_by_name(name)
    if not user:
        print('There is no user having that name.')
        return
    
    user.first_name= input('Enter a first_name for the user: ') or user.first_name
    user.last_name = input('Enter a last_name for the user: ') or user.last_name
    user.country = input('Enter a country for the user: ') or user.country
    user.state = input('Enter a state for the user: ') or user.state
 

    session.commit()
    print('User has been updated!')
    
def delete_user() -> None:
    name = input('Enter the name of the user to be deleted: ')
    user = get_user_by_name(name)
    if not user:
        print('There is no user with that name.')
        return
    
    if confirm_action(f"are you sure you want to delete :{user.first_name}?"):
        session.delete(user)
        session.commit()
        print(f"User has been deleted.")

def delete_address() -> None:
    name= input('Enter the name of the user related to the address: ')
    user = get_user_by_name(name)
    
    for address in user.addresses:
        print(f"Address ID: {address.id}, Email: {address.email_address}")

    address_id = input('Enter the id of the Address to delete: ')
    address = next((t for t in user.addresses if str(t.id) == address_id), None)

    if confirm_action(f"are you sure you want to delete :{address.id}?"):
        session.delete(address)
        session.commit()
        print('Address has been deleted.')


def main():
        actions = {
            "1": add_user,
            "2": add_address,
            "3": query_users,
            "4": query_addresses_by_name,
            "5": query_addresses_all,
            "6": update_user,
            "7": delete_user,
            "8": delete_address,
        }
        while True:
            print("\nOptions:\n1. Add User\n2. Add Address\n3. Query Users\n4. Query Addresses By Name\n5. Query Addresses By All\n6. Update User\n7. Delete User\n8. Delete Address\n9. Exit")
            choice = input('Enter an option: ')
            if choice == "9":
                print('GoodBye')
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("That's not an option.")

if __name__ == '__main__':
    main()















