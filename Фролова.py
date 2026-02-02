from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton

KV = '''
BoxLayout:
    orientation: 'vertical'
    padding: 20
    spacing: 15

    MDLabel:
        text: "Калькулятор ИМТ"
        halign: "center"
        font_style: "H4"
        size_hint_y: None
        height: 50

    MDTextField:
        id: height_field
        hint_text: "Рост (см)"
        mode: "rectangle"
        input_filter: "int"
        max_text_length: 3

    MDTextField:
        id: weight_field
        hint_text: "Вес (кг)"
        mode: "rectangle"
        input_filter: "float"

    MDTextField:
        id: age_field
        hint_text: "Возраст (18-99)"
        mode: "rectangle"
        input_filter: "int"
        max_text_length: 2

    BoxLayout:
        orientation: 'horizontal'
        size_hint_y: None
        height: 50

        MDLabel:
            text: "Пол:"
            halign: "right"
            size_hint_x: 0.3

        BoxLayout:
            orientation: 'horizontal'
            spacing: 20

            MDCheckbox:
                id: male_box
                group: "gender"
                active: True

            MDLabel:
                text: "М"

            MDCheckbox:
                id: female_box
                group: "gender"

            MDLabel:
                text: "Ж"

    MDRaisedButton:
        id: calc_button
        text: "Рассчитать ИМТ"
        size_hint_x: 1
        pos_hint: {"center_x": 0.5}
        on_press: app.calculate_bmi()

    ScrollView:
        MDLabel:
            id: result_label
            text: "Введите данные и нажмите 'Рассчитать ИМТ'"
            halign: "center"
            theme_text_color: "Secondary"
            size_hint_y: None
            height: self.texture_size[1] + 50
'''


class SimpleBMIApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.dialog = None

    def build(self):
        self.theme_cls.primary_palette = "Blue"
        return Builder.load_string(KV)

    def calculate_bmi(self):
        try:
            height = self.get_height()
            weight = self.get_weight()
            age = self.get_age()
            gender = self.get_gender()
            if not all([height, weight, age]):
                self.show_error("Ошибка", "Пожалуйста, заполните все поля корректно")
                return

            bmi = self.calculate_bmi_value(weight, height)
            min_norm, max_norm = self.get_normal_range(age, gender)
            category, color = self.get_bmi_category(bmi, min_norm, max_norm)
            recommendation = self.get_recommendation(bmi, min_norm, max_norm, gender, age)
            result = self.format_result(bmi, category, min_norm, max_norm, recommendation)
            self.root.ids.result_label.text = result
            self.root.ids.result_label.theme_text_color = "Custom"
            self.root.ids.result_label.text_color = color
        except ValueError as e:
            self.show_error("Ошибка ввода", str(e))
        except Exception as e:
            self.show_error("Ошибка", f"Произошла ошибка: {str(e)}")

    def get_height(self):
        height_text = self.root.ids.height_field.text.strip()
        if not height_text:
            raise ValueError("Введите рост")
        height = float(height_text)
        if height < 50 or height > 250:
            raise ValueError("Рост должен быть от 50 до 250 см")
        return height
    def get_weight(self):
        weight_text = self.root.ids.weight_field.text.strip()
        if not weight_text:
            raise ValueError("Введите вес")
        weight = float(weight_text)
        if weight < 20 or weight > 300:
            raise ValueError("Вес должен быть от 20 до 300 кг")
        return weight
    def get_age(self):
        age_text = self.root.ids.age_field.text.strip()
        if not age_text:
            raise ValueError("Введите возраст")
        age = int(age_text)
        if age < 18 or age > 99:
            raise ValueError("Возраст должен быть от 18 до 99 лет")
        return age
    def get_gender(self):
        if self.root.ids.male_box.active:
            return "М"
        else:
            return "Ж"
    def calculate_bmi_value(self, weight, height):
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        return round(bmi, 1)

    def get_normal_range(self, age, gender):
        if gender == "М":
            if 18 <= age <= 30:
                return 19.0, 25.0
            elif 31 <= age <= 50:
                return 20.0, 26.0
            else:
                return 21.0, 27.0
        else:
            if 18 <= age <= 30:
                return 18.5, 24.0
            elif 31 <= age <= 50:
                return 19.0, 25.0
            elif 51 <= age <= 65:
                return 20.0, 26.0
            else:
                return 21.0, 27.0

    def get_bmi_category(self, bmi, min_norm, max_norm):
        if bmi < min_norm:
            return "Ниже нормы", (1, 0, 0, 1)
        elif min_norm <= bmi <= max_norm:
            return "В норме", (0, 0.6, 0, 1)
        else:
            return "Выше нормы", (1, 0.5, 0, 1)

    def get_recommendation(self, bmi, min_norm, max_norm, gender, age):
        if bmi < min_norm:
            recommendations = [
                "Увеличьте потребление белка (мясо, рыба, яйца, творог)",
                "Добавьте в рацион полезные жиры (орехи, авокадо, оливковое масло)",
                "Регулярно питайтесь 4-5 раз в день",
                "Выполняйте силовые тренировки 2-3 раза в неделю",
                "Проконсультируйтесь с диетологом для составления плана питания"
            ]
        elif bmi > max_norm:
            recommendations = [
                "Снизьте калорийность рациона на 10-15%",
                "Увеличьте потребление овощей и клетчатки",
                "Ограничьте быстрые углеводы и сладости",
                "Занимайтесь кардио 3-4 раза в неделю по 30 минут",
                "Пейте достаточное количество воды (1.5-2 литра в день)"
            ]
        else:
            recommendations = [
                "Продолжайте придерживаться сбалансированного питания",
                "Поддерживайте регулярную физическую активность",
                "Следите за соотношением БЖУ в рационе",
                "Проходите ежегодный медицинский осмотр",
                "Сохраняйте режим сна 7-8 часов в сутки"
            ]

        # Дополнительные рекомендации по возрасту и полу
        if gender == "Ж" and age > 50:
            recommendations.append("Особое внимание уделите продуктам, богатым кальцием")
        if age > 60:
            recommendations.append("Регулярно проверяйте уровень витамина D")

        return "\n• ".join([""] + recommendations)

    def format_result(self, bmi, category, min_norm, max_norm, recommendation):
        """Форматирование результата для вывода"""
        return f"""[b]Результаты расчёта:[/b]

ИМТ: {bmi}
Категория:{category}
Норма для ваших параметров:{min_norm}-{max_norm}

Рекомендации:{recommendation}

Интерпретация ИМТ:
• Менее {min_norm} - ниже нормы
• {min_norm}-{max_norm} - нормальный вес
• Более {max_norm} - выше нормы

Примечание: ИМТ является ориентировочным показателем.
Для точной оценки состава тела рекомендуется консультация специалиста."""

    def show_error(self, title, message):
        if not self.dialog:
            self.dialog = MDDialog(
                title=title,
                text=message,
                buttons=[
                    MDFlatButton(
                        text="OK",
                        on_release=self.close_dialog
                    )
                ]
            )
        self.dialog.text = message
        self.dialog.title = title
        self.dialog.open()

    def close_dialog(self, *args):
        if self.dialog:
            self.dialog.dismiss()


if __name__ == '__main__':
    SimpleBMIApp().run()