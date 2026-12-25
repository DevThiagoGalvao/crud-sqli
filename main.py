from database import SessionLocal
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
import models, schemas

app = FastAPI()

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally: 
        db.close()

@app.post("/produtos", status_code=201, response_model=schemas.ProdutoResponse) 
def create_produto(produto: schemas.ProdutoCreate, db: Session = Depends(get_db)): 
    novo = models.Produto(**produto.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

@app.get("/produtos", response_model=list[schemas.ProdutoResponse]) 
def listar_produtos(db: Session = Depends(get_db)): 
    return db.query(models.Produto).filter(models.Produto.secreto == False).all() 

@app.get("/produtos/buscar-seguro", response_model=list[schemas.ProdutoResponse])
def buscar_produtos_seguro(nome:str, db: Session = Depends(get_db)):
    return db.query(models.Produto).filter(models.Produto.nome.ilike(f"%{nome}%"), models.Produto.secreto == False).all()

@app.put("/produtos/{produto_id}", response_model=schemas.ProdutoResponse)
def atualizar_produto(produto_id: int, dados: schemas.ProdutoUpdate, db: Session = Depends(get_db)):
    produto = db.query(models.Produto).filter(models.Produto.id == produto_id, models.Produto.secreto == False).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    for key, value in dados.model_dump(exclude_unset=True).items():
        setattr(produto, key, value)
    db.commit()
    db.refresh(produto)
    return produto

@app.delete("/produtos/{produto_id}", status_code=204)
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(models.Produto).filter(models.Produto.id == produto_id, models.Produto.secreto == False).first()

    if not produto: 
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    db.delete(produto)
    db.commit()
    return None




