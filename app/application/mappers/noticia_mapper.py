from app.domain.models.noticia import Noticia


class NoticiaApplicationMapper:
    @staticmethod
    def to_dict(noticia: Noticia) -> dict:
        return {
            "id": noticia.id,
            "titulo": noticia.titulo,
            "contenido": noticia.contenido,
            "usuario_id": noticia.usuario_id,
            "estado": noticia.estado.value if hasattr(noticia.estado, "value") else noticia.estado,
            "fecha_publicacion": noticia.fecha_publicacion.isoformat() if noticia.fecha_publicacion else None,
        }