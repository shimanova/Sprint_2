class Movies:
    def __init__(self):
        # Инициализируем пустой список self.movies через конструктор
        self.movies = []
    
    def add_movie(self, movie):
        # Метод принимает параметр movie и добавляет его в конец списка self.movies
        self.movies.append(movie)

class Comedy(Movies):
    def add_movie(self, movie):
        # Вызываем метод родительского класса для добавления фильма в список
        super().add_movie(movie)
        # Возвращаем записи вида Комедии: '[]'
        return f'Комедии: {self.movies}'

class Drama(Movies):
    def add_movie(self, movie):
        # Вызываем метод родительского класса для добавления фильма в список
        super().add_movie(movie)
        # Возвращаем записи вида Драмы: '[]'
        return f'Драмы: {self.movies}'

# Создаем объект класса Comedy и вызываем метод add_movie()
comedy_result = Comedy().add_movie('Большой куш')
print(comedy_result)

# Создаем объект класса Drama и вызываем метод add_movie()
drama_result = Drama().add_movie('Оружейный барон')
print(drama_result)  