
from src.utils.types_utils import InterfaceCheck

class UserData(InterfaceCheck):
    id: int
    username: str
    hashed_password: str