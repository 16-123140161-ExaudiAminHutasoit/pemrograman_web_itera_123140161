from library_api.models.author import Author
from library_api.models.book import Book


def test_author_and_book_models(dbsession):
    """Test Author and Book models and their 1-to-Many relationship."""
    author = Author(
        name='Pramoedya Ananta Toer',
        email='pram@example.com',
        bio='Sastrawan Indonesia.',
    )
    dbsession.add(author)
    dbsession.flush()

    book = Book(
        title='Bumi Manusia',
        isbn='978-979-97312-3-4',
        published_year=1980,
        price=120000.0,
        author_id=author.id,
    )
    dbsession.add(book)
    dbsession.flush()

    assert author.id is not None
    assert author.is_active is True
    assert book.id is not None
    assert book.author_id == author.id
    assert book.author.name == 'Pramoedya Ananta Toer'
    assert len(author.books) == 1


def test_home_endpoint(testapp):
    """Test root health endpoint."""
    res = testapp.get('/', status=200)
    assert res.json == {'status': 'ok', 'service': 'LibraryAPI'}


def test_author_crud_endpoints(testapp):
    """Test full CRUD lifecycle for /api/v1/authors."""
    # Create
    res = testapp.post_json(
        '/api/v1/authors',
        {
            'name': 'Dee Lestari',
            'email': 'dee@example.com',
            'bio': 'Penulis serial Supernova.',
        },
        status=201,
    )
    author = res.json
    author_id = author['id']
    assert author['name'] == 'Dee Lestari'
    assert author['email'] == 'dee@example.com'

    # Duplicate email rejected
    testapp.post_json(
        '/api/v1/authors',
        {'name': 'Duplicate', 'email': 'dee@example.com'},
        status=400,
    )

    # Read All
    res = testapp.get('/api/v1/authors', status=200)
    assert any(a['id'] == author_id for a in res.json)

    # Read Detail
    res = testapp.get(f'/api/v1/authors/{author_id}', status=200)
    assert res.json['name'] == 'Dee Lestari'

    # Update
    res = testapp.put_json(
        f'/api/v1/authors/{author_id}',
        {'name': 'Dewi Lestari', 'bio': 'Novelis dan musisi.'},
        status=200,
    )
    assert res.json['name'] == 'Dewi Lestari'

    # Delete (soft delete)
    testapp.delete(f'/api/v1/authors/{author_id}', status=204)
    testapp.get(f'/api/v1/authors/{author_id}', status=404)


def test_book_crud_endpoints(testapp):
    """Test full CRUD lifecycle and validation for /api/v1/books."""
    # Create author first
    author_res = testapp.post_json(
        '/api/v1/authors',
        {'name': 'Eka Kurniawan', 'email': 'eka@example.com'},
        status=201,
    )
    author_id = author_res.json['id']

    # Invalid author_id rejected
    testapp.post_json(
        '/api/v1/books',
        {
            'title': 'Orphan Book',
            'isbn': '978-000-0000-00-1',
            'published_year': 2020,
            'price': 50000.0,
            'author_id': 99999,
        },
        status=400,
    )

    # Create book
    res = testapp.post_json(
        '/api/v1/books',
        {
            'title': 'Cantik Itu Luka',
            'isbn': '978-602-03-2478-4',
            'published_year': 2002,
            'price': 115000.0,
            'description': 'Novel fiksi sejarah.',
            'author_id': author_id,
        },
        status=201,
    )
    book = res.json
    book_id = book['id']
    assert book['title'] == 'Cantik Itu Luka'
    assert book['author']['name'] == 'Eka Kurniawan'

    # Duplicate ISBN rejected
    testapp.post_json(
        '/api/v1/books',
        {
            'title': 'Duplicate ISBN',
            'isbn': '978-602-03-2478-4',
            'published_year': 2005,
            'price': 75000.0,
            'author_id': author_id,
        },
        status=400,
    )

    # Read All & Author Books
    res = testapp.get('/api/v1/books', status=200)
    assert any(b['id'] == book_id for b in res.json)

    res = testapp.get(f'/api/v1/authors/{author_id}/books', status=200)
    assert len(res.json) == 1
    assert res.json[0]['id'] == book_id

    # Read Detail
    res = testapp.get(f'/api/v1/books/{book_id}', status=200)
    assert res.json['isbn'] == '978-602-03-2478-4'

    # Update
    res = testapp.put_json(
        f'/api/v1/books/{book_id}',
        {'price': 125000.0},
        status=200,
    )
    assert res.json['price'] == 125000.0

    # Delete (soft delete)
    testapp.delete(f'/api/v1/books/{book_id}', status=204)
    testapp.get(f'/api/v1/books/{book_id}', status=404)
