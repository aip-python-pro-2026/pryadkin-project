from datetime import datetime


class TimeLogger:
    '''
    Логгирует время
    '''
    def __init__(self):
        self.marks: list[datetime] = []

    def __enter__(self):
        self.start = datetime.now()
        return self

    def mark(self):
        self.marks.append(datetime.now())


    def __exit__(self, exc_type, exc_val, exc_tb):
        stop = datetime.now()
        print(f'Время выполнения {(stop - self.start).total_seconds()} секунд')
        if len(self.marks) == 0:
            return
        print('Отметки времени:')
        for mark in self.marks:
            print(f'На {(mark -self.start).total_seconds()} секундах')

