from flask import Flask
import random

app = Flask(__name__)

blagues = [
    "Quelle est la différence entre un Juif et une pizza ? La pizza ne hurle pas quand tu la mets au four.",
    "Pourquoi les Noirs courent plus vite que les Blancs ? Les deux premiers prix sont un boulot et une cellule.",
    "Qu'est-ce qui est pire qu'un bébé dans une poubelle ? Un bébé dans dix poubelles qui gagne le concours de tri sélectif.",
    "Pourquoi les femmes ont les jambes écartées sur les photos de mariage ? Pour que le mec puisse enfin respirer tranquille après.",
    "Quelle est la différence entre une femme et un terroriste ? Avec le terroriste on peut encore négocier.",
    "Pourquoi les Chinois ont les yeux bridés ? Parce qu'ils ont dit « sourire » juste avant la photo de Tiananmen.",
    "Qu'est-ce qu'une féministe avec un soir de Nouvel An ? Une meuf qui hurle « bonne année » en espérant que quelqu’un l’écoute enfin.",
    "Pourquoi les Arabes portent la moustache ? Pour ressembler à leur mère préférée.",
    "Quelle est la différence entre un handicapé mental et un banc ? Le banc peut servir à quelque chose quand on le retourne.",
    "Pourquoi Dieu a créé l’homme avant la femme ? Parce qu’il ne voulait pas de conseils pendant qu’il bossait."
]

@app.route('/blague')
def get_blague():
    return random.choice(blagues)

if __name__ == '__main__':
    print("Ouvre sur ton navigateur http://127.0.0.1:5000/blague autant que tu veux")
    app.run(host='0.0.0.0', port=5000)
