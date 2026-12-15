import importlib

ft = importlib.import_module("flet")
import random 
import math
from operator import itemgetter #pour ordonner la liste selon la distance
import threading
import time



class AntColony:
    def __init__(self, distances, nodes_field,n_ants, n_best, n_iterations, decay, alpha=1, beta=2):
        
        self.distances=distances
        self.nodes_field=nodes_field
        self.nb_fourmis=n_ants
        self.nb_iterations=n_iterations
        self.nb_best=n_best
        self.decay=decay
        self.alpha=alpha
        self.beta=beta
        self.best_path=None
        self.best_dist=float('inf')
        self.pherom=[[1 for i in range(self.nodes_field)]for i in range(self.nodes_field)]

    def compute_path_distance(path,self):
        S=0
        for i in range(len(path)-1):
            S+=self.distances[i][i+1]
        S+=self.distances[0][-1]
        return S

    def generate_all_pants(self):
        all=[]
        for i in range(self.nb_fourmis):
            i0=random(0,len(self.distances)-1)
            path=[i0]
            while len(path)<=self.nodes_field:
                p=self.compute_move_probabilities(path)
                city=self.choose_next_city(p)
                path.append(city)
            
        dist=self.compute_path_distance(path)
        all.append((path,dist))
        return all

    def compute_move_probabilities(self, path):
        actual=path[-1]
        prob=[]
        s=0
        for i in range(len(path)):
            if i in path:
                prob[i]=0
            else : 
                prob[i]=(self.pheromone[actual][i]**self.alpha)/(self.distance[actual][i]**self.beta)
                s+=prob[i]
        return prob/s

    def choose_next_city(self,probabilite):
        x=random.choices([i for i in range(self.nodes_field)],probabilite)
        return x

    def deposit_pheromones(self,all_paths):
        chemins_ord=sorted(all_paths, key=itemgetter(1))
        choix=chemins_ord[::self.nb_best]
        for chemin in choix:
            for i in range(len(chemin)):
                self.pherom[chemin[i]][chemin[i+1]]=100/self.distances[[chemin[i]][chemin[i+1]]]
                self.pherom[chemin[i+1]][chemin[i]]=100/self.distances[[chemin[i+1]][chemin[i]]]
        return self.pherom
    
    def evaporate_pheromones(self):
        for i in range(len(self.pherom)):
            for j in range(len(self.pherom)):
                self.pherom[i][j]*=self.decay
        return self.pherom

    def run(self,update_callback,stop_event):
        for i in range(self.nb_iterations):
            tous_chemins=self.generate_all_pants
            meilleur_chemin=sorted(tous_chemins,itemgetter(1))[0]
            meilleur_distance=sorted(tous_chemins,itemgetter(1))[1]
        if meilleur_distance<self.best_dist:
            self.best_path=meilleur_chemin
        self.deposit_pheromones(meilleur_chemin)
        self.evaporate_pheromones

        if stop_event:
            return self.best_path,self.best_dist




            






def main(page):
    nodes=[] 
    distances = []
    pheromones = []
    best_path = []
    iteration = 0
    running = False
    stop_event = threading.Event()

    best_field = ft.TextField(label="Best ants", value="3", width=150)
    decay_field = ft.TextField(label="Evaporation", value="0.95", width=150)
    alpha_field = ft.TextField(label="Alpha", value="1", width=150)
    beta_field = ft.TextField(label="Beta", value="2", width=150)

    status_text=ft.Text(str(running))
    iteration_text =ft.Text(f"Iteration: {iteration}")
    moy=[x for sous_liste in pheromones for x in sous_liste]/len([x for sous_liste in pheromones for x in sous_liste])

    pheromone_text = ft.Text(f"Pheromones moyen: {moy}")
    path_text = ft.Text("Best path: ", size=14)

    
    page.theme_mode = ft.ThemeMode.LIGHT
    titre=ft.Text("Algorithm Vizualisation", color="blue", size=24, weight="bold")
    page.padding = 20
    #test_bouton=ft.Button("Click me", on_click=lambda e: print("Button clicked!"))
    

    noeud_field=ft.TextField(label='Nombre de noeud', value='20',width=100)
    fourmis_field=ft.TextField(label='Nombre de fourmis', value='15',width=100)
    itérations_field=ft.TextField(label='Nombre d\'itérations', value='100',width=100)
    #page.add(ft.Row([noeud, fourmis, itérations]))

    graph=ft.Container(width=400, height=400, bgcolor="white", border=ft.Border.all(2, "blue"))
    #page.add(graph)



    ready=ft.Text("Ready to start", color="green", size=16, weight="bold")
    #page.add(ready)





    def generates_nodes():
        global nodes
        try: 
            num_nodes = int(noeud_field.value)
        except:
            num_nodes = 20

        print(num_nodes)
        nodes=[]
        for i in range(num_nodes):
            x = random.randint(50,550)
            y = random.randint(50, 450)
            nodes.append((x, y))
        draw_graph()
        distances = compute_distance()
        print(f"Distance entre 0 et 1: {distances[0][1]}")
        return nodes

    def compute_distance():
            n=len(nodes)
            dist=[[0 for i in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(n):
                    if i==j:
                        dist[i][j]=0
                    else : 
                        dist[i][j]=(nodes[i][0]-nodes[j][0])**2+(nodes[i][1]-nodes[j][1])**2
            return dist

    def draw_graph():
        shapes=[]
        for noeud in nodes:
            x=noeud[0]
            y=noeud[1]
            point=ft.Container(width=20, height=20,bgcolor="green",
        border_radius=10,
        left=x-10, top=y-10,
        content=ft.Text(str(noeud), size=10, color="white"),
        alignment=ft.alignment.Alignment(0, 0)
    )
            shapes.append(point)
        graph.content=ft.Stack(controls=shapes, width=600, height=500)
        page.update()
        return shapes

    gen_nodes=ft.Button(
        "Generate Graph",
        on_click=lambda e: generates_nodes()
    )

    page.add(ft.Column([titre,ft.Row([noeud_field,fourmis_field,itérations_field]),gen_nodes,ft.Divider(),ready,graph]))
    generates_nodes()

ft.run(main)