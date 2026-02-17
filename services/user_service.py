from utils.logger import logger
from utils.exceptions import InvalidInputError


def create_user(name: str):
    if not name:
        logger.error("Attempted to create user with empty name")
        raise InvalidInputError("Name cannot be empty")

    logger.info(f"User created successfully: {name}")
    return {"name": name}
