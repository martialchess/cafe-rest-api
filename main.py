from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean

'''
Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)

# CREATE DB
class Base(DeclarativeBase):
    pass
# Connect to Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# Cafe TABLE Configuration
class Cafe(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[str] = mapped_column(String(250), nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)

    def to_dict(self):
        dictionary = {}
        # Loop through each column in the data record
        for column in self.__table__.columns:
            # Create a new dictionary entry;
            # where the key is the name of the column
            # and the value is the value of the column
            dictionary[column.name] = getattr(self, column.name)
        return dictionary
        # Method 2. Alternatively use Dictionary Comprehension to do the same thing.
        # return {column.name: getattr(self, column.name) for column in self.__table__.columns}


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/random")
def get_random_cafe():
    cafe = db.session.execute(db.select(Cafe).order_by(db.func.random())).scalar()
    if cafe:
        return jsonify(cafe=cafe.to_dict())
    else:
        return jsonify(error={"Not Found": "No cafes available"}), 404

# @app.route("/all", methods=["GET"])
# def get_all_cafes():
#     if request.method == "GET":
#         location = request.args.get("loc")
#         if location:
#             cafes = db.session.execute(db.select(Cafe).filter_by(location=location)).scalars().all()
#         else:
#             cafes = db.session.execute(db.select(Cafe)).scalars().all()
#         return jsonify(cafes=[cafe.to_dict() for cafe in cafes])


# @app.route("/all", methods=["GET"])
# def get_all_cafes():
#     if request.method == "GET":
#         cafes = db.session.execute(db.select(Cafe).where(Cafe.location  == "Peckham")).scalars().all()
#         return jsonify(cafes=[cafe.to_dict() for cafe in cafes])

@app.route("/all", methods=["GET"])
def get_all_cafes():
    if request.method == "GET":
        location = request.args.get("loc")
        if location:
            cafes = db.session.execute(db.select(Cafe).where(Cafe.location == location)).scalars().all()
        else:
            cafes = db.session.execute(db.select(Cafe)).scalars().all()
        return jsonify(cafes=[cafe.to_dict() for cafe in cafes])
    
@app.route("/update-price/<cafe_id>", methods=["PATCH"])
def update_price(cafe_id):
    new_price = request.form.get("coffee_price") or request.json.get("coffee_price")
    cafe = db.session.get(Cafe, cafe_id)
    if cafe:
        cafe.coffee_price = new_price
        db.session.commit()
        return jsonify(success="Price updated", cafe=cafe.to_dict())
    else:
        return jsonify(error="Cafe not found"), 404


@app.route("/report-closed/<cafe_id>", methods=["DELETE"])
def delete_cafe(cafe_id):
    api_key = request.args.get("api-key")
    if api_key == "TopSecretAPIKey":
        cafe = db.session.get(Cafe, cafe_id)
        if cafe:
            db.session.delete(cafe)
            db.session.commit()
            return jsonify(success="Cafe deleted")
        else:
            return jsonify(error="Cafe not found"), 404
    else:
        return jsonify(error="Forbidden. Incorrect API Key."), 403


@app.route("/search", methods=["GET"])
def search_cafes():
    if request.method == "GET":
        query_params = {}
        for column in Cafe.__table__.columns:
            value = request.args.get(column.name)
            if value is not None:
                # Convert boolean fields to bool
                if isinstance(column.type, Boolean):
                    value = value.lower() in ["true", "1", "yes"]
                query_params[column.name] = value
        cafes = db.session.execute(db.select(Cafe).filter_by(**query_params)).scalars().all()
        if cafes:
            return jsonify(cafes=[cafe.to_dict() for cafe in cafes])
        else:
            return jsonify(error={"Not Found": "Sorry, no cafes match your search."}), 404


@app.route("/add", methods=["POST"])
def post_new_cafe():
    if request.method == "POST":
        new_cafe = Cafe(
            name=request.form.get("name"),
            map_url=request.form.get("map_url"),
            img_url=request.form.get("img_url"),
            location=request.form.get("location"),
            has_sockets=bool((request.form.get("has_sockets"))),
            has_toilet=bool((request.form.get("has_toilet"))),
            has_wifi=bool((request.form.get("has_wifi"))),
            can_take_calls=bool((request.form.get("can_take_calls"))),
            seats=request.form.get("seats"),
            coffee_price=request.form.get("coffee_price"),
        )
        db.session.add(new_cafe)
        db.session.commit()
        return jsonify(response={"success": "Successfully added the new cafe."}), 200

# @app.route("/random", methods=["GET"])
# def get_random_cafe():
#     cafe = db.session.execute(db.select(Cafe).order_by(db.func.random())).scalar()
#     if cafe:
#         return jsonify(
#             cafe={
#                 "id": cafe.id,
#                 "name": cafe.name,
#                 "map_url": cafe.map_url,
#                 "img_url": cafe.img_url,
#                 "amenities": {
#                     "seats": cafe.seats,
#                     "has_toilet": cafe.has_toilet,
#                     "has_wifi": cafe.has_wifi,
#                     "has_sockets": cafe.has_sockets,
#                     "can_take_calls": cafe.can_take_calls,
#                     "coffee_price": cafe.coffee_price,
#                 }
#             }
#         )
#     else:
#         return jsonify(error={"Not Found": "No cafes available"}), 404


# HTTP GET - Read Record

# HTTP POST - Create Record

# HTTP PUT/PATCH - Update Record

# HTTP DELETE - Delete Record


if __name__ == '__main__':
    app.run(debug=True)
