from services.user_service import create_user
from utils.logger import logger
from utils.exceptions import AppException


def main():
    try:
        user = create_user("Shanzay")
        logger.info(f"Application completed successfully: {user}")

    except AppException as e:
        logger.error(f"Application error occurred: {e}")

    except Exception as e:
        logger.critical(f"Unexpected system error: {e}")


if __name__ == "__main__":
    main()
