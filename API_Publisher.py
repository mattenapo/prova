import asyncio
import tornado.web

publisher = [
  {
    "name": "Einaudi",
    "founded_year": 1933,
    "country": "Italia"
  },
  {
    "name": "Penguin Random House",
    "founded_year": 2013,
    "country": "USA"
  },
  {
    "name": "Mondadori",
    "founded_year": 1907,
    "country": "Italia"
  },
  {
    "name": "HarperCollins",
    "founded_year": 1989,
    "country": "USA"
  },
  {
    "name": "Feltrinelli",
    "founded_year": 1954,
    "country": "Italia"
  }
]

books = [
  {
    "title": "Il barone rampante",
    "author": "Italo Calvino",
    "genre": "Romanzo",
    "year": 1957,
    "publisher_id": "OBJECT_ID_EINAUDI"
  },
  {
    "title": "Se una notte d'inverno un viaggiatore",
    "author": "Italo Calvino",
    "genre": "Romanzo",
    "year": 1979,
    "publisher_id": "OBJECT_ID_EINAUDI"
  },
  {
    "title": "Il nome della rosa",
    "author": "Umberto Eco",
    "genre": "Giallo",
    "year": 1980,
    "publisher_id": "OBJECT_ID_EINAUDI"
  },
  {
    "title": "Il codice da Vinci",
    "author": "Dan Brown",
    "genre": "Giallo",
    "year": 2003,
    "publisher_id": "OBJECT_ID_PENGUIN"
  },
  {
    "title": "Harry Potter e la pietra filosofale",
    "author": "J.K. Rowling",
    "genre": "Fantasy",
    "year": 1997,
    "publisher_id": "OBJECT_ID_PENGUIN"
  },
  {
    "title": "Il signore degli anelli",
    "author": "J.R.R. Tolkien",
    "genre": "Fantasy",
    "year": 1954,
    "publisher_id": "OBJECT_ID_PENGUIN"
  },
  {
    "title": "1984",
    "author": "George Orwell",
    "genre": "Romanzo",
    "year": 1949,
    "publisher_id": "OBJECT_ID_MONDADORI"
  },
  {
    "title": "Hunger Games",
    "author": "Suzanne Collins",
    "genre": "Fantasy",
    "year": 2008,
    "publisher_id": "OBJECT_ID_MONDADORI"
  },
  {
    "title": "La ragazza del treno",
    "author": "Paula Hawkins",
    "genre": "Giallo",
    "year": 2015,
    "publisher_id": "OBJECT_ID_MONDADORI"
  },
  {
    "title": "Harry Potter e il prigioniero di Azkaban",
    "author": "J.K. Rowling",
    "genre": "Fantasy",
    "year": 1999,
    "publisher_id": "OBJECT_ID_HARPERCOLLINS"
  },
  {
    "title": "Il piccolo principe",
    "author": "Antoine de Saint-Exupéry",
    "genre": "Romanzo",
    "year": 1943,
    "publisher_id": "OBJECT_ID_HARPERCOLLINS"
  },
  {
    "title": "Il vecchio e il mare",
    "author": "Ernest Hemingway",
    "genre": "Romanzo",
    "year": 1952,
    "publisher_id": "OBJECT_ID_HARPERCOLLINS"
  },
  {
    "title": "Sostiene Pereira",
    "author": "Antonio Tabucchi",
    "genre": "Romanzo",
    "year": 1994,
    "publisher_id": "OBJECT_ID_FELTRINELLI"
  },
  {
    "title": "La ragazza del treno",
    "author": "Paula Hawkins",
    "genre": "Giallo",
    "year": 2015,
    "publisher_id": "OBJECT_ID_FELTRINELLI"
  },
  {
    "title": "Cecità",
    "author": "José Saramago",
    "genre": "Romanzo",
    "year": 1995,
    "publisher_id": "OBJECT_ID_FELTRINELLI"
  }
]



class FirstHandler(tornado.web.RequestHandler):
    def get(self, name = None):
        if name:
            name = name.get(name)
        else:
            self.write({"case editrici": list(name.values())})

    def post(self):
        data = tornado.escape.json_decode(self.request.body)
        new_name = len(publisher[1]) + 1
        publisher[1][new_name] = {"name": "", **data}
        self.write(publisher[1][new_name])


class SecondHandler(tornado.web.RequestHandler):
    def get(self, publisher_id = None):
        if publisher_id:
            casa_editrice = books.get(publisher_id)
            if books:
                self.write(casa_editrice)
            else:
                self.write("casa editrice non presente")
        else:
            self.write({"case editrici": list(books.values())})

    def put(self, publisher_id = None):
        data = tornado.escape.json_decode(self.request.body)
        if publisher_id:
            id = books.get(int(publisher_id))
            if id:
                books[int(publisher_id)] = {"publisher_id": int(id), **data}
            else:
                self.write("errore, publisher_id non trovato")
        else:
            self.write("errore, id non presente")

    def delete(self, publisher_id = None):
        if publisher_id:
            if publisher_id in books:
                del books[publisher_id]
            else:
                self.write("errore, libro non trovato")
        else:
            self.write("errore id non trovato")


class ThirdHandler(tornado.web.RequestHandler):
    def get(self, publisher_id = None):
        self.get({"libri": list(books.values())})

        genere = self.get_query_argument("genere", None)
        if genere:
            filtro_genere = [genere for genere in books if genere["genre"] == genere]
        categories = sorted(set(genere["genere"] for genere in books)) if books else []
        print(categories)
        print(genere)
        print(filtro_genere)

    def post(self):
        data = tornado.escape.json_decode(self.request.body)
        new_id = len(books) + 1
        books[new_id] = {"publisher_id": new_id, **data}
        self.write(books[new_id])


class FourthHandler(tornado.web.RequestHandler):
    pass