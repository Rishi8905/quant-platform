"""Topic: connecting Python to MySQL. Every SQL script reuses this file."""

# getpass asks for a password without showing it on screen.
from getpass import getpass

# create_engine builds the object that manages database connections.
from sqlalchemy import create_engine
# text() marks a string as an SQL command.
from sqlalchemy import text
# URL builds the database address safely, even if the password has @ or #.
from sqlalchemy.engine import URL


def get_engine():
    """Ask for the password and return an engine for quant_platform."""
    # Build the database address piece by piece.
    url = URL.create(
        drivername="mysql+pymysql",  # database type + driver
        username="quant_user",       # the login you created
        password=getpass("MySQL password for quant_user: "),  # stays hidden
        host="localhost",            # this laptop
        port=3306,                   # MySQL's port
        database="quant_platform",   # the database to use
    )
    # Hand the finished engine back to whoever called this function.
    return create_engine(url)


# This part runs only when you run db.py itself, as a connection test.
if __name__ == "__main__":
    # connect() opens a connection; "with" closes it automatically afterwards.
    with get_engine().connect() as connection:
        # DATABASE() returns the database we are connected to.
        name = connection.execute(text("SELECT DATABASE()")).scalar()
        # scalar() took the single value out of the result; now print it.
        print("Connected to:", name)