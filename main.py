import tkinter as tk
import math

# Настройки программы
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 650

START_SIDE = 460
STEP = 35

MIN_SIDE = 40

class NestedTriangles:
    def __init__(self, root):
        self.root = root
        self.root.title("Вложенные треугольники")
        self.root.geometry("800x650")
        self.root.resizable(False, False)

        # Создание холста для рисования
        self.canvas = tk.Canvas(
            root,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT - 80,
            bg="#F0F6FF"
        )
        self.canvas.pack()

        # Список размеров треугольников
        self.triangles = [START_SIDE]

        # Информация о программе
        self.info = tk.Label(
            root,
            text="Enter — добавить | D — удалить | Esc — выход",
            font=("Arial", 12)
        )
        self.info.pack(pady=10)

        # Обработка клавиш
        self.root.bind("<KeyPress>", self.handle_key)
        self.root.focus_set()

        # Первоначальная отрисовка
        self.draw_triangles()

    def add_triangle(self):
        # Получаем размер последнего треугольника
        new_side = self.triangles[-1] - STEP

        if new_side >= MIN_SIDE:
            self.triangles.append(new_side)
            self.draw_triangles()

    def remove_triangle(self):
        # Удаляем последний треугольник
        if len(self.triangles) > 1:
            self.triangles.pop()
            self.draw_triangles()

    def draw_triangles(self):
        # Очищаем холст
        self.canvas.delete("all")

        # Центр окна
        center_x = WINDOW_WIDTH / 2
        center_y = WINDOW_HEIGHT / 2 

        # Рисуем все треугольники
        for side in self.triangles:
            height = side * math.sqrt(3) / 2

            # Координаты трёх вершин
            points = [
                center_x, center_y - 2 * height / 3,
                center_x - side / 2, center_y + height / 3,
                center_x + side / 2, center_y + height / 3
            ]

            self.canvas.create_polygon(
                points,
                outline="#2457A6",
                fill="",
                width=3
            )

        # Обновляем информацию
        self.info.config(
            text=f"Треугольников: {len(self.triangles)} | "
                 f"Enter — добавить | D — удалить | Esc — выход"
        )

    def handle_key(self, event):
        if event.keysym == "Return":
            self.add_triangle()

        elif event.keysym.lower() == "d":
            self.remove_triangle()

        elif event.keysym == "Escape":
            self.root.destroy()

# Запуск программы
if __name__ == "__main__":
    root = tk.Tk()
    app = NestedTriangles(root)
    root.mainloop()