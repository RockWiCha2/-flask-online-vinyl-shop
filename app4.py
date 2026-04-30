from flask import (
    Flask,
    render_template,
    abort,
    session,
    redirect,
    url_for,
    request,
    flash,
    jsonify
)
from flask_wtf import FlaskForm
from wtforms import IntegerField, SubmitField, StringField
from wtforms.validators import DataRequired, NumberRange, Regexp
from flask_bootstrap import Bootstrap
import sqlite3
import os

app = Flask(__name__)
bootstrap = Bootstrap(app)
app.config['SECRET_KEY'] = "top secret password don't tell anyone this"


# DB 
def get_db_connection():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, 'products.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


# FORMS 
class AddToBasketForm(FlaskForm):
    quantity = IntegerField(
        'Quantity',
        validators=[DataRequired(), NumberRange(min=1, max=99)]
    )
    submit = SubmitField('Add to basket')


class CheckoutForm(FlaskForm):
    card_number = StringField(
        'Card Number',
        validators=[
            DataRequired(),
            Regexp(r'^[0-9\s-]{16,19}$', message="Enter a valid card number")
        ]
    )
    name = StringField('Name', validators=[DataRequired()])
    submit = SubmitField('Pay')


# ROUTES 
@app.route('/')
@app.route('/')
def galleryPage():
    sort = request.args.get('sort', 'name')
    artist = request.args.get('artist', '')
    genre = request.args.get('genre', '')

    allowedSorts = {
        'name': 'name ASC',
        'price_low': 'price ASC',
        'price_high': 'price DESC',
        'impact': 'impact ASC'
    }

    orderBy = allowedSorts.get(sort, 'name ASC')

    conn = get_db_connection()

    query = "SELECT * FROM products WHERE 1=1"
    params = []

    if artist:
        query += " AND artist = ?"
        params.append(artist)

    if genre:
        query += " AND genre = ?"
        params.append(genre)

    query += f" ORDER BY {orderBy}"

    products = conn.execute(query, params).fetchall()

    artistsQuery = "SELECT DISTINCT artist FROM products WHERE 1=1"
    artistParams = []

    if genre:
        artistsQuery += " AND genre = ?"
        artistParams.append(genre)

    artistsQuery += " ORDER BY artist ASC"

    artists = conn.execute(
        artistsQuery,
        artistParams
    ).fetchall()

    genresQuery = "SELECT DISTINCT genre FROM products WHERE 1=1"
    genreParams = []

    if artist:
        genresQuery += " AND artist = ?"
        genreParams.append(artist)

    genresQuery += " ORDER BY genre ASC"

    genres = conn.execute(genresQuery, genreParams).fetchall()

    conn.close()

    return render_template(
        'index.html',
        products=products,
        currentSort=sort,
        currentArtist=artist,
        currentGenre=genre,
        artists=artists,
        genres=genres
    )

@app.route('/product-preview/<int:productId>')
def productPreview(productId):
    conn = get_db_connection()

    product = conn.execute(
        'SELECT * FROM products WHERE id = ?',
        (productId,)
    ).fetchone()

    conn.close()

    if product is None:
        return jsonify({'error': 'Product not found'}), 404

    return jsonify({
        'name': product['name'],
        'price': product['price'],
        'description': product['description'],
        'impact': product['impact'],
        'artist': product['artist'],
        'genre': product['genre'],
        'image': product['image']
    })

@app.route('/SingleProduct/<int:productId>')
def singleProductPage(productId):
    conn = get_db_connection()
    product = conn.execute(
        'SELECT * FROM products WHERE id = ?',
        (productId,)
    ).fetchone()
    conn.close()

    if product is None:
        abort(404)

    form = AddToBasketForm()

    return render_template(
        'SingleProduct.html',
        product=product,
        form=form,
        productId=productId
    )


@app.route('/add_to_basket/<int:productId>', methods=['POST'])
def addToBasket(productId):
    conn = get_db_connection()
    product = conn.execute(
        'SELECT * FROM products WHERE id = ?',
        (productId,)
    ).fetchone()
    conn.close()

    if product is None:
        abort(404)

    form = AddToBasketForm()

    if form.validate_on_submit():
        qty = form.quantity.data

        if 'basket' not in session:
            session['basket'] = {}

        basket = session['basket']
        productId = str(productId)

        basket[productId] = basket.get(productId, 0) + qty
        session['basket'] = basket

        return redirect(url_for('basketPage'))

    return redirect(url_for('galleryPage'))


@app.route('/remove_from_basket/<int:productId>')
def removeFromBasket(productId):
    basket = session.get('basket', {})
    productId = str(productId)

    basket.pop(productId, None)
    session['basket'] = basket

    return redirect(url_for('basketPage'))


@app.route('/clear_basket')
def clearBasket():
    session.pop('basket', None)
    return redirect(url_for('basketPage'))


@app.route('/basket')
def basketPage():
    basket = session.get('basket', {})
    items = []
    total = 0

    conn = get_db_connection()

    for productId, quantity in basket.items():
        product = conn.execute(
            'SELECT * FROM products WHERE id = ?',
            (productId,)
        ).fetchone()

        if product:
            price = float(product['price'])
            subtotal = price * quantity
            total += subtotal

            items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal
            })

    conn.close()

    return render_template('basket.html', items=items, total=total)


# CHECKOUT
@app.route('/checkout', methods=['GET', 'POST'])
def checkoutPage():
    form = CheckoutForm()
    basket = session.get('basket', {})

    if not basket:
        return redirect(url_for('galleryPage'))

    if form.validate_on_submit():
        session.pop('basket', None)
        return render_template('success.html')

    return render_template('checkout.html', form=form)


# RUN 
if __name__ == '__main__':
    app.run(debug=True, port=5001)