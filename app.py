from flask import Flask, request
from flask_restful import Resource, Api, abort

app = Flask(__name__)
api = Api(app)


books = {}
current_id = 1


def get_book_or_404(book_id):
    if book_id not in books:
        abort(404, message=f"Book with ID {book_id} not found")
    return books[book_id]


class BookListResource(Resource):
    def get(self):
        author_filter = request.args.get('author')
        all_books = list(books.values())
        if author_filter:
            filtered = [book for book in all_books if book["author"].lower() == author_filter.lower()]
            return filtered, 200
        return all_books, 200

    def post(self):
        global current_id
        data = request.get_json()

        
        if not data:
            abort(400, message="Missing JSON data")
        if not data.get("title") or not data.get("author") or not data.get("year"):
            abort(400, message="Fields 'title', 'author', and 'year' are required")

    
        book = {
            "id": current_id,
            "title": data["title"],
            "author": data["author"],
            "year": data["year"]
        }
        books[current_id] = book
        current_id += 1
        return book, 201


class BookResource(Resource):
    def get(self, id):
        return get_book_or_404(id), 200

    def put(self, id):
        book = get_book_or_404(id)
        data = request.get_json()

        if "title" in data:
            book["title"] = data["title"]
        if "author" in data:
            book["author"] = data["author"]
        if "year" in data:
            book["year"] = data["year"]

        return book, 200

    def delete(self, id):
        get_book_or_404(id)
        del books[id]
        return {"message": f"Book {id} deleted"}, 200


api.add_resource(BookListResource, "/books")
api.add_resource(BookResource, "/books/<int:id>")

if __name__ == '__main__':
    app.run(debug=True)
