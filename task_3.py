class PointsForPlace:
    def get_points_for_place(self, place):
        # Изначально количество очков равно нулю
        points = 0
        
        # Проверка условий
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
        elif place < 1:
            print('Спортсмен не может занять нулевое или отрицательное место')
        else:
            # Начисление очков по формуле: 101 - place
            points = 101 - place
        
        return points


class PointsForMeters:
    def get_points_for_meters(self, meters):
        # Изначально количество очков равно нулю
        points = 0
        
        # Проверка условий
        if meters < 0:
            print('Количество метров не может быть отрицательным')
        else:
            # Начисление очков по формуле: meters * 0.5
            points = meters * 0.5
        
        return points


class TotalPoints(PointsForPlace, PointsForMeters):
    # Метод можно сделать статическим, так как он не использует self
    @staticmethod
    def get_total_points(meters, place):
        # Создаем временные объекты для расчета
        place_calc = PointsForPlace()
        meters_calc = PointsForMeters()
        
        # Получаем очки за место и за метры
        place_points = place_calc.get_points_for_place(place)
        meters_points = meters_calc.get_points_for_meters(meters)
        
        # Суммируем результаты
        total = place_points + meters_points
        return total


# Тестирование
points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10))