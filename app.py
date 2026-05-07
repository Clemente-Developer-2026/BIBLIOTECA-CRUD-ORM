from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///biblioteca.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Autor(db.Model):
    __tablename__ = "autores"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    nacionalidad = db.Column(db.String, nullable=False)

    libros = db.relationship('Libro', back_populates='autor', cascade="all, delete-orphan")

    def __repr__(self):
        return f"Autor: {self.nombre}, Nacionalidad: {self.nacionalidad}"


class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'))

    autor = db.relationship('Autor', back_populates='libros')
    libro_genero = db.relationship('Libro_Genero', back_populates='libro',cascade="all, delete-orphan")

    def __repr__(self):
        return f"Libro: {self.title}, Autor: {self.autor.nombre}, Nacionalidad: {self.autor.nacionalidad}"


class Genero(db.Model):
    __tablename__ = "generos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)

    libro_genero = db.relationship('Libro_Genero', back_populates='genero')

    def __repr__(self):
        return f"Genero: {self.nombre}"


class Libro_Genero(db.Model):
    __tablename__ = "libro_genero"
    libro_id = db.Column(db.Integer, db.ForeignKey('libros.id'), primary_key=True)
    genero_id = db.Column(db.Integer, db.ForeignKey('generos.id'), primary_key=True)

    libro = db.relationship('Libro', back_populates='libro_genero')
    genero = db.relationship('Genero', back_populates='libro_genero')

    def __repr__(self):
        return f"Libro: {self.libro.title}, Genero: {self.genero.nombre}"


def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada exitosamente")

def insertar_datos():
    with app.app_context():
        autor1 = Autor(nombre="Ever Clemente", nacionalidad="Boliviano")
        autor2 = Autor(nombre="Jorge Lopez", nacionalidad="Colombiano")
        autor3 = Autor(nombre="Maria Garcia", nacionalidad="Mexicana")

        libro1 = Libro(title="Don Quijote de la mancha", anio=2004, autor=autor3)
        libro2 = Libro(title="Sangre en cadenas", anio=2006, autor=autor1)
        libro3 = Libro(title="La vida despues de la muerte", anio=2005, autor=autor2)
        libro4 = Libro(title="Los 10 pasos de la vida", anio=2021, autor=autor3)
        libro5 = Libro(title="Viajando por las montañas", anio=2026, autor=autor1)

        genero1 = Genero(nombre="Accion")
        genero2 = Genero(nombre="Romantico")
        genero3 = Genero(nombre="Fantastico")
        genero4 = Genero(nombre="Terror")

        libro_genero1 = Libro_Genero(libro=libro2, genero=genero1)
        libro_genero2 = Libro_Genero(libro=libro1, genero=genero2)
        libro_genero3 = Libro_Genero(libro=libro3, genero=genero4)
        libro_genero4 = Libro_Genero(libro=libro5, genero=genero3)
        libro_genero5 = Libro_Genero(libro=libro4, genero=genero3)

        db.session.add_all([autor1,autor2,autor3,libro1,libro2,libro3,libro4,libro5,genero1
                            ,genero2,genero3,genero4,libro_genero1,libro_genero2,libro_genero3,libro_genero4,libro_genero5])
        db.session.commit()

def consultar_datos():
    with app.app_context():
        libro_autor = Libro.query.all()
        print("\nLISTA DE LOS LIBROS EN LA BIBLIOTECA")
        for libro in libro_autor:
            print(libro)
            for gen in libro.libro_genero:
                print(gen)

def actualizar_datos():
    with app.app_context():
        libro = Libro.query.filter_by(id=3).first()

        if libro:
            libro.title = "Frontera si cadenas"
            db.session.commit()
            print("Titulo actualizado correctamente")
        else:
            print("Libro no encontrado")

def eliminar_datos():
    with app.app_context():
        autor = Autor.query.filter_by(id=3).first()

        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("Autor y sus libros eliminados correctamente")
        else:
            print("Autor no encontrado")

if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #actualizar_datos()
    eliminar_datos()
    consultar_datos()