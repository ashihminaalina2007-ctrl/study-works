import os
import openpyxl
from openpyxl import Workbook
from openpyxl.chart import BarChart, PieChart, Reference

SRC = 'E:\\zagruzki\\ПР_2_учебный_набор_данных.xlsx'
OUT = 'E:\\zagruzki\\ПР_2_результаты_обработка_визуализация.xlsx'

PROBLEMS = [
    'долго ищем книгу',
    'очереди на выдаче',
    'ручное оформление заявлений',
    'нет мест в читальном зале',
]


def num(v):
    try:
        return float(str(v).strip())
    except Exception:
        return None


def main():
    wb = openpyxl.load_workbook(SRC, data_only=True)
    ws_data = wb['Данные']
    ws_q = wb['Вопросы']

    rows = []
    for r in ws_data.iter_rows(min_row=2, values_only=True):
        resp, q, ans = r[0], r[1], r[2]
        if resp is None and q is None and ans is None:
            continue
        rows.append((str(resp), str(q), str(ans)))

    respondents = sorted({r[0] for r in rows})

    mentions = {p: 0 for p in PROBLEMS}
    for resp, q, ans in rows:
        if q == 'В1' and ans in mentions:
            mentions[ans] += 1

    yes = sum(1 for r in rows if r[1] == 'В2' and r[2] == 'Да')
    no = sum(1 for r in rows if r[1] == 'В2' and r[2] == 'Нет')

    ratings = [num(r[2]) for r in rows if r[1] == 'В3']
    ratings = [x for x in ratings if x is not None]
    avg_rating = sum(ratings) / len(ratings) if ratings else 0.0
    n_numeric = len(ratings)
    sum_mentions = sum(mentions.values())

    out = Workbook()
    out.remove(out.active)

    ws_data_out = out.create_sheet('Данные')
    ws_data_out.append(['Респондент', 'Вопрос', 'Ответ'])
    for r in ws_data.iter_rows(min_row=2, values_only=True):
        if r[0] is None and r[1] is None and r[2] is None:
            continue
        ws_data_out.append(list(r))

    ws_sum = out.create_sheet('Сводка')
    ws_sum.append(['ПР № 2. Сводка по данным обследования'])
    ws_sum.append([])
    ws_sum.append(['Проблема', 'Число упоминаний'])
    for p in PROBLEMS:
        ws_sum.append([p, mentions[p]])
    ws_sum.append([])
    ws_sum.append(['Показатель', 'Значение'])
    ws_sum.append(['Средняя оценка удобства библиотеки (СРЗНАЧ по В3)', round(avg_rating, 2)])
    ws_sum.append(['Число шкальных ответов (СЧЁТ числовых)', n_numeric])
    ws_sum.append(['Число опрошенных (СЧЁТ строк)', len(respondents)])
    ws_sum.append(['Сумма упоминаний по проблемам (СУММ)', sum_mentions])

    ws_piv = out.create_sheet('Сводная таблица')
    ws_piv.append(['Вопрос', 'Количество ответов'])
    for code in ['В1', 'В2', 'В3', 'В4']:
        cnt = sum(1 for r in rows if r[1] == code)
        ws_piv.append([code, cnt])

    ws_sum.append([])
    ws_sum.append(['Вопрос', 'Ответ', 'Частота'])
    ws_sum.append(['В2', 'Да', yes])
    ws_sum.append(['В2', 'Нет', no])

    ws_ch = out.create_sheet('Диаграммы')
    data = Reference(ws_sum, min_col=2, min_row=4, max_row=7)
    cats = Reference(ws_sum, min_col=1, min_row=4, max_row=7)
    bar = BarChart()
    bar.type = 'col'
    bar.title = 'Проблемы процесса по данным опроса'
    bar.y_axis.title = 'Число упоминаний'
    bar.x_axis.title = 'Пробема'
    bar.add_data(data, titles_from_data=True)
    bar.set_categories(cats)
    ws_ch.add_chart(bar, 'A1')

    data_pie = Reference(ws_sum, min_col=3, min_row=16, max_row=17)
    cats_pie = Reference(ws_sum, min_col=1, min_row=16, max_row=17)
    pie = PieChart()
    pie.title = 'Доли ответов на вопрос В2'
    pie.add_data(data_pie)
    pie.set_categories(cats_pie)
    ws_ch.add_chart(pie, 'A20')

    out.save(OUT)
    print('SAVED OK')


if __name__ == '__main__':
    main()
