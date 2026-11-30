import numpy as np

# Broj aktivnih korisnika za 12 uzastopnih sati
korisnici = np.array([120,150,180,200,170,190,220,210,160,140])

# Broj korisnika za peti sat
print("Broj korisnika za peti sat:", korisnici[4])

# Broj korisnika za poslednja četiri sata
print("Poslednja četiri sata:", korisnici[-4:])

# Ukupan broj aktivnih korisnika kroz 12 sati
print("Ukupan broj korisnika:", korisnici.sum())

# Prosečan broj korisnika po satu
print("Prosečan broj korisnika po satu:", korisnici.mean())

# Sat sa max. brojem korisnika
max_sat = np.argmax(korisnici)   # indeks najveće vrednosti
print("Sat sa najvećim brojem korisnika:", max_sat + 1)
print("Broj korisnika u tom satu:", korisnici[max_sat])

#####################################################################

import numpy as np

# Redovi = serveri, kolone = CPU, RAM, disk usage (%)
data = np.array([
    [45, 60, 70],
    [55, 65, 80],
    [40, 50, 75],
    [60, 70, 85],
    [50, 55, 65]
])

# Dimenzije matrice
print("Dimenzije matrice:", data.shape)

# Broj servera i broj metrika
print("Broj servera:", data.shape[0])
print("Broj metrika:", data.shape[1])

# Prosečna vrednost svake metrike (po kolonama)
print("Prosečan CPU, RAM, disk:", data.mean(axis=0))

# Prosečna potrošnja resursa za svaki server (po redovima)
proseci_servera = data.mean(axis=1)
print("Prosečna potrošnja po serveru:", proseci_servera)

# Server sa najvećom prosečnom potrošnjom
najveci = np.argmax(proseci_servera)
print("Server sa najvećom potrošnjom:", najveci + 1)
print("Njegova prosečna potrošnja:", proseci_servera[najveci])


#####################################################################

import numpy as np

execution_times = np.array([
    12, 45, 67, 120, 34, 89, 150, 23, 56, 200,
    41, 98, 113, 30, 78
])

# Procesi koji su trajali duže od 100 sekundi
duzi_od_100 = execution_times[execution_times > 100]
print("Procesi duži od 100 s:", duzi_od_100)

# Procesi koji su trajali između 40 i 100 sekundi
izmedju = execution_times[(execution_times >= 40) & (execution_times <= 100)]
print("Procesi između 40 i 100 s:", izmedju)

# Broj procesa koji su trajali kraće od 50 sekundi
broj_kracih = np.sum(execution_times < 50)
print("Broj procesa kraćih od 50 s:", broj_kracih)

# Indeksi procesa koji su trajali duže od 100 sekundi
indeksi = np.where(execution_times > 100)[0]
print("Indeksi procesa dužih od 100 s:", indeksi)

# Prosečno vreme izvršavanja svih procesa
print("Prosečno vreme izvršavanja:", execution_times.mean())