from kivy.lang import Builder
from kivymd.app import MDApp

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

    MDTextField:
        id: weight_field
        hint_text: "Вес (кг)"
        mode: "rectangle"

    MDTextField:
        id: age_field
        hint_text: "Возраст (18-99)"
        mode: "rectangle"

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
        on_press: app.show_message()

    MDLabel:
        id: result_label
        text: "Результат появится здесь"
        halign: "center"
        theme_text_color: "Secondary"
'''


class SimpleBMIApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        return Builder.load_string(KV)

    def show_message(self):
        print("Кнопка нажата! Интерфейс работает.")


if __name__ == '__main__':
    SimpleBMIApp().run()