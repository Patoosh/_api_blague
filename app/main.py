from flask import Flask, request
import psycopg2
import random
import os

app = Flask(__name__)

db_host = os.environ['DB_HOST']
db_user = os.environ['DB_USER']
db_password = os.environ['DB_MDP']
db_name = os.environ['DB_NAME']

conn = psycopg2.connect(
    host=db_host,
    user=db_user,
    password=db_password,
    database=db_name
)

blagues_de_base = [
    "Quelle est la différence entre un Juif et une pizza ? La pizza ne hurle pas quand tu la mets au four.",
    "Pourquoi les Noirs courent plus vite que les Blancs ? Les deux premiers prix sont un boulot et une cellule.",
    "Qu'est-ce qui est pire qu'un bébé dans une poubelle ? Un bébé dans dix poubelles qui gagne le concours de tri sélectif.",
    "Pourquoi les femmes ont les jambes écartées sur les photos de mariage ? Pour que le mec puisse enfin respirer tranquille après.",
    "Quelle est la différence entre une femme et un terroriste ? Avec le terroriste on peut encore négocier.",
    "Pourquoi les Chinois ont les yeux bridés ? Parce qu'ils ont dit « sourire » juste avant la photo de Tiananmen.",
    "Pourquoi les Arabes portent la moustache ? Pour ressembler à leur mère préférée.",
    "Quelle est la différence entre un handicapé mental et un banc ? Le banc peut servir à quelque chose quand on le retourne.",
    "Pourquoi Dieu a créé l’homme avant la femme ? Parce qu’il ne voulait pas de conseils pendant qu’il bossait."
    "Pourquoi Anne Frank n’a jamais gagné à cache-cache ? Parce que même quand elle gagnait, tout le monde finissait par la retrouver."
]

cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS blagues (
        id SERIAL PRIMARY KEY,
        texte TEXT NOT NULL
    )
''')
conn.commit()

cursor.execute("SELECT COUNT(*) FROM blagues")
if cursor.fetchone()[0] == 0:
    for blague in blagues_de_base:
        cursor.execute("INSERT INTO blagues (texte) VALUES (%s)", (blague,))
    conn.commit()

@app.route('/blague')
def get_blague():
    cursor.execute("SELECT texte FROM blagues")
    blagues = cursor.fetchall()
    if not blagues:
        return "Pas de blagues ! Ajoute-en avec /ajouter?texte=ta blague"
    return random.choice(blagues)[0]

@app.route('/ajouter')
def ajouter_blague():
    texte = request.args.get('texte')
    if not texte:
        return "Il faut un parametre texte ! Ex: /ajouter?texte=ma blague"
    cursor.execute("INSERT INTO blagues (texte) VALUES (%s)", (texte,))
    conn.commit()
    return f"Blague ajoutee : {texte}"

if __name__ == '__main__':
    print("API Blagues")
    print("- /blague : avoir une blague random")
    print("- /ajouter?texte=... : ajouter une blague")
    app.run(host='0.0.0.0', port=5000)
