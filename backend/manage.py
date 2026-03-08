from src.db import engine
import argparse
parser = argparse.ArgumentParser(description="Manage the application.")

def new_super_user():
    from src.models.users import User
    from sqlmodel import Session

    while True:
        input_username = input("Enter superuser username: ")
        input_email = input("Enter superuser email: ")
        input_password = input("Enter superuser password: ")
        
        hashed_password = User.hash_password(input_password)
        user = User(username=input_username, hashed_password=hashed_password, email=input_email, admin=True)
        if User.validate_password(input_password):
            print(User.validate_password(input_password))
            continue
        if user.validate():
            print(user.validate())
            continue
        break

    with Session(engine) as session:
        session.add(user)
        session.commit()
        print(f"Superuser {input_username} created successfully.")
    
def makemigrations():
    name_change = input("Enter a name for the migration (e.g., 'add_users_table'): ")
    command = f"alembic revision --autogenerate -m '{name_change}'"
    import os
    os.system(command)

def migrate():
    command = "alembic upgrade head"
    import os
    os.system(command)

def delete_user():
    from src.models.users import User
    from sqlmodel import Session, select

    username = input("Enter the username of the user to delete: ")
    with Session(engine) as session:
        statement = select(User).where(User.username == username)
        user = session.exec(statement).first()
        if user:
            session.delete(user)
            session.commit()
            print(f"User {username} deleted successfully.")
        else:
            print(f"User {username} not found.")
    
if __name__ == "__main__":
    parser.add_argument(
        "command",
        choices=[
            "create_superuser",
            "makemigrations",
            "migrate",
            "delete_user",
            ],
            help="Command to execute"
        )
    args = parser.parse_args()

    if args.command == "create_superuser":
        new_super_user()

    if args.command == "makemigrations":
        makemigrations()

    if args.command == "migrate":
        migrate()
    
    if args.command == "delete_user":
        delete_user()