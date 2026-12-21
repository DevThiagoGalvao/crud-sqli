from database import Base, engine
from datetime import datetime
from sqlalchemy import func, String
from sqlalchemy.orm import mapped_column, Mapped

class Produto(Base):
    __tablename__ = "produtos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(255), nullable=False)
    descricao: Mapped[str | None] = mapped_column(String(255), nullable=True)
    preco: Mapped[float] = mapped_column(nullable=False)
    secreto: Mapped[bool] = mapped_column(default=False, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(server_default=func.now())

    if __name__ == "__main__":
        Base.metadata.create_all(bind=engine)
        print("Tabela 'produtos' criada com sucesso!")