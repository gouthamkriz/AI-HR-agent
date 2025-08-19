from sqlalchemy.orm import declarative_base
from core.database import Base

# Use the Base from core.database to avoid duplication
Base = Base
