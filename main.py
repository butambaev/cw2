import flet as ft
from db import main_db

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    shopping_list_column = ft.Column(spacing=15)
    current_filter = "all"

    def show_items():
        shopping_list_column.controls.clear()
        for item_id, item_name, _, purchased in main_db.get_list(current_filter):
            shopping_list_column.controls.append(create_item_row(item_id, item_name, purchased))
        page.update()

    def create_item_row(item_id, item_name, purchased):
        checkbox = ft.Checkbox(value=bool(purchased), on_change=lambda e: mark_as_purchased(item_id, e.control.value))

        def edit_click(_):
            item_name_field.read_only = False
            item_name_field.update()

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=edit_click)

        def save_click(_):
            main_db.change_item(item_id, newname=item_name_field.value)
            item_name_field.read_only = True
            item_name_field.update()
            show_items()

        save_button = ft.IconButton(icon=ft.Icons.SAVE_ALT_ROUNDED, on_click=save_click)

        def delete_click(_):
            main_db.remove_item(item_id)
            show_items()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, icon_color=ft.Colors.RED, on_click=delete_click)

        item_name_field = ft.TextField(value=item_name, read_only=True, expand=True)

        return ft.Row([checkbox, item_name_field, edit_button, save_button, delete_button])

    def mark_as_purchased(item_id, is_purchased):
        main_db.change_item(item_id, bought=int(is_purchased))
        show_items()

    def clear_purchased_items(_):
        main_db.remove_done()
        show_items()

    def add_new_item(_):
        if name_input.value:
            name = name_input.value
            item_id = main_db.add_new(name, 1) 
            shopping_list_column.controls.append(create_item_row(item_id, name, None))
            name_input.value = None
            page.update()
            show_items()

    def set_filter(filter_value):
        nonlocal current_filter
        current_filter = filter_value
        show_items()

    name_input = ft.TextField(label="Товар", expand=True, on_submit=add_new_item)
    add_button = ft.IconButton(icon=ft.Icons.ADD, on_click=add_new_item)

    filter_buttons_row = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Не куплено", on_click=lambda e: set_filter("notbought")),
        ft.ElevatedButton("Куплено", on_click=lambda e: set_filter("bought")),
    ], alignment=ft.MainAxisAlignment.SPACE_AROUND)

    clear_purchased_button = ft.ElevatedButton("Удалить купленные", on_click=clear_purchased_items, bgcolor=ft.Colors.RED_ACCENT_100)

    input_row = ft.Row([name_input, add_button])
    page.add(input_row, shopping_list_column, filter_buttons_row, clear_purchased_button)

    show_items()

if __name__ == "__main__":
    main_db.start_db()
    ft.app(target=main, view=ft.WEB_BROWSER)
