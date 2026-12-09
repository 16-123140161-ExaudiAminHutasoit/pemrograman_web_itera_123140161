import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.author import Author
from ..models.book import Book


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()
    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)

        author1 = dbsession.query(Author).filter_by(email='andrea.hirata@example.com').first()
        if not author1:
            author1 = Author(
                name='Andrea Hirata',
                email='andrea.hirata@example.com',
                bio='Penulis novel Laskar Pelangi asal Belitung.',
                is_active=True,
            )
            dbsession.add(author1)
            dbsession.flush()

        author2 = dbsession.query(Author).filter_by(email='tere.liye@example.com').first()
        if not author2:
            author2 = Author(
                name='Tere Liye',
                email='tere.liye@example.com',
                bio='Penulis produktif novel fiksi Indonesia.',
                is_active=True,
            )
            dbsession.add(author2)
            dbsession.flush()

        seed_books = [
            Book(
                title='Laskar Pelangi',
                isbn='978-979-3062-79-2',
                published_year=2005,
                price=89000.0,
                description='Kisah inspiratif anak-anak Belitung.',
                author_id=author1.id,
                is_active=True,
            ),
            Book(
                title='Bumi',
                isbn='978-602-03-0112-9',
                published_year=2014,
                price=95000.0,
                description='Novel pembuka serial Dunia Paralel.',
                author_id=author2.id,
                is_active=True,
            ),
        ]

        for item in seed_books:
            if not dbsession.query(Book).filter_by(isbn=item.isbn).first():
                dbsession.add(item)


if __name__ == '__main__':
    main()
