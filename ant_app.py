import importlib

ft = importlib.import_module("flet")

def main(page):
    page.theme_mode = ft.ThemeMode.LIGHT
    titre=ft.Text("Algorithm Vizualisation", color="BLUE", size=24, weight="bold")
    page.padding = 20
    #test_bouton=ft.Button("Click me", on_click=lambda e: print("Button clicked!"))
    

    noeud=ft.TextField(label='Nombre de noeud', value='20',width=100)
    fourmis=ft.TextField(label='Nombre de fourmis', value='15',width=100)
    itérations=ft.TextField(label='Nombre d\'itérations', value='100',width=100)
    #page.add(ft.Row([noeud, fourmis, itérations]))

    graph=ft.Container(width=400, height=400, bgcolor="blue", border=ft.Border.all(2, "blue"))
    #page.add(graph)

    ready=ft.Text("Ready to start", color="green", size=16, weight="bold")
    #page.add(ready)
    page.add(ft.Column([titre,ft.Row([noeud, fourmis, itérations]),ft.Divider(),ready, graph]))
ft.run(main)
    