import importlib

ft = importlib.import_module("flet")

def main(page):
    titre=ft.Text("Titre", color="BLUE", size=20)
    test_bouton=ft.Button("Test", on_click=lambda e: print("Bouton cliqué"))
    page.add(ft.Column([titre, test_bouton]))

ft.run(main)
    