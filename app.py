from flask import Flask, render_template, abort

app = Flask(__name__)

BOOKS_LIST = [(1, 'Księga I – Gospodarstwo'), (2, 'Księga II – Zamek'), (3, 'Księga III – Umizgi'), (4, 'Księga IV – Dyplomatyka i Łowy'), (5, 'Księga V – Kłótnia'), (6, 'Księga VI – Zaścianek'), (7, 'Księga VII – Rada'), (8, 'Księga VIII – Zajazd'), (9, 'Księga IX – Bitwa'), (10, 'Księga X – Emigracja. Jacek'), (11, 'Księga XI – Rok 1812'), (12, 'Księga XII – Kochajmy się')]

@app.route('/')
def home():
    return render_template('index.html', books=BOOKS_LIST, active=0)

@app.route('/k<int:book_id>')
def read_book(book_id):
    if book_id < 1 or book_id > 12:
        abort(404)
    return render_template(f'k{book_id}.html', books=BOOKS_LIST, active=book_id)

if __name__ == '__main__':
    app.run(debug=True)
