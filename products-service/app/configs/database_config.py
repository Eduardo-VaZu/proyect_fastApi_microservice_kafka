from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.configs.env_config import env_config

engine = create_async_engine(
    env_config.database_url,  # URL de conexión a la base de datos
    echo=True,  # Muestra las consultas SQL ejecutadas en la consola
    future=True,  # Utiliza las nuevas APIs de SQLAlchemy 2.0
    pool_pre_ping=True,  # Verifica la validez de la conexión antes de usarla
    pool_size=10,  # Número de conexiones que se mantienen abiertas en el pool
    max_overflow=20,  # Conexiones adicionales permitidas en picos de demanda
)


AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

Base = declarative_base()
