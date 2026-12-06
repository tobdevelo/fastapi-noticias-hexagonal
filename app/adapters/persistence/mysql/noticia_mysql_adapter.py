from typing import List, Optional
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.models import NoticiaModel
from app.domain.constants import NoticiaEstado
from app.domain.models.noticia import Noticia
from app.domain.ports.noticia_repository_port import NoticiaRepositoryPort


class NoticiaMySQLAdapter(NoticiaRepositoryPort):
    def __init__(self, db: Session):
        self.db = db

    def _to_domain(self, model: NoticiaModel) -> Noticia:
        estado_enum = (
            NoticiaEstado(model.estado)
            if model.estado in [e.value for e in NoticiaEstado]
            else NoticiaEstado.PUBLICADA
        )
        return Noticia(
            id=model.id,
            titulo=model.titulo,
            contenido=model.contenido,
            usuario_id=model.autor_id,
            estado=estado_enum,
            fecha_publicacion=model.creado_en,
        )

    def save(self, noticia: Noticia) -> Noticia:
        estado_val = noticia.estado.value if hasattr(noticia.estado, "value") else str(noticia.estado)
        model = NoticiaModel(
            titulo=noticia.titulo,
            contenido=noticia.contenido,
            estado=estado_val,
            autor_id=noticia.usuario_id,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._to_domain(model)

    def find_by_id(self, noticia_id: int) -> Optional[Noticia]:
        model = self.db.query(NoticiaModel).filter(NoticiaModel.id == noticia_id).first()
        return self._to_domain(model) if model else None

    def find_all(self) -> List[Noticia]:
        models = self.db.query(NoticiaModel).all()
        return [self._to_domain(m) for m in models]

    def update(self, noticia: Noticia) -> Noticia:
        model = self.db.query(NoticiaModel).filter(NoticiaModel.id == noticia.id).first()
        if model:
            estado_val = noticia.estado.value if hasattr(noticia.estado, "value") else str(noticia.estado)
            model.titulo = noticia.titulo
            model.contenido = noticia.contenido
            model.estado = estado_val
            self.db.commit()
            self.db.refresh(model)
        return self._to_domain(model)

    def delete(self, noticia_id: int) -> None:
        model = self.db.query(NoticiaModel).filter(NoticiaModel.id == noticia_id).first()
        if model:
            self.db.delete(model)
            self.db.commit()