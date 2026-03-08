from flask import (
    Flask,
    render_template,
    abort,
    session,
    redirect,
    url_for
)
from flask_wtf import FlaskForm
from wtforms import IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange
from flask_bootstrap import Bootstrap
import sqlite3

app = Flask(__name__)
bootstrap = Bootstrap(app)
app.config['SECRET_KEY'] = "top secret password don't tell anyone this"


def get_db_connection():
    conn = sqlite3.connect('products.db')
    conn.row_factory = sqlite3.Row
    return conn


class AddToBasketForm(FlaskForm):
    quantity = IntegerField(
        'Quantity',
        validators=[DataRequired(), NumberRange(min=1, max=99)]
    )
    submit = SubmitField('Add to basket')


@app.route('/')
def galleryPage():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('index.html', products=products)


@app.route('/SingleProduct/<int:productId>', methods=['GET'])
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

        if productId in basket:
            basket[productId] += qty
        else:
            basket[productId] = qty

        session['basket'] = basket

        return redirect(url_for('basketPage'))

    return redirect(url_for('galleryPage'))


@app.route('/remove_from_basket/<int:productId>')
def removeFromBasket(productId):
    basket = session.get('basket', {})
    productId = str(productId)

    if productId in basket:
        del basket[productId]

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
            price = float(product['price'].replace('£', ''))
            subtotal = price * quantity
            total += subtotal

            items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal
            })

    conn.close()

    return render_template('basket.html', items=items, total=total)


if __name__ == '__main__':
    app.run(debug=True, port=5001)