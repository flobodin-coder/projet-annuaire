import sqlite3

conn = sqlite3.connect('MP4_annuaire.db')
cur = conn.cursor()
data = ('Bodin', 'Gerôme', '0672759620', 'Gerôme.b@gmail.com', 'amis') 
cur.execute("DROP TABLE IF EXISTS annuaire")
cur.execute("CREATE TABLE IF NOT EXISTS annuaire(Nom TEXT, Prenom TEXT, Telephone TEXT, Email TEXT, Qualite TEXT )")
cur.execute("INSERT INTO annuaire(Nom,Prenom,Telephone,Email,Qualite) VALUES(?, ?, ?, ?, ?)", data)
conn.commit()
cur.close()
conn.close()