# -*- coding: utf-8 -*-
"""
Created on Sat Nov 21 13:21:03 2026

@author: kouoh elombo levi
"""

import matplotlib.pyplot as plt
import math

INPUT_FILE = "input/data_small.csv"

# List for the days and bacteria counts for the antiobiotic treatement
days_abx = []
bacteria_abx = []

#list for the days and bacteria counts for the placebo
days_pla = []
bacteria_pla = []
mouse_pla = []
mouse_abx = []

fd = open(INPUT_FILE, "r", encoding="utf-8")
#We skip the first line to get to the part with the data we need
line = fd.readline() 
line = fd.readline() 

while line != '':
    clean_line = line.replace('\n', '')
    if clean_line != '':
        data = clean_line.split(';')
        #Telling the program where to find the data's titles
        treatment = data[2]
        day = int(data[5])
        site = data[8]
        bacteria = float(data[9])
        mouse = data[1]
        
        # Keeping the data for the colon part
        if site.lower() == 'colon':
            if treatment.lower() == "antibiotic":
                days_abx.append(day)
                bacteria_abx.append(bacteria)
                mouse_abx.append(mouse)
            elif treatment.lower() == "placebo":
                days_pla.append(day)
                bacteria_pla.append(bacteria)
                mouse_pla.append(mouse)
                
    line = fd.readline()
fd.close()



# 1. Get every day of the experiment 
unique_days = []
for d in days_abx:
    if d not in unique_days:
        unique_days.append(d)
unique_days.sort()


# 2. Lists used for the graphs 
mean_abx = []
min_abx = []
max_abx = []

mean_pla = []
min_pla = []
max_pla = []

# 3. We calculate the biggest curve, the lowest curve and the curve made out of the average of both curves
for current_day in unique_days:
    # Antibiotic
    day_values_abx = []
    for i in range(len(days_abx)):
        if days_abx[i] == current_day:
            day_values_abx.append(bacteria_abx[i])
    mean_abx.append(sum(day_values_abx) / len(day_values_abx))
    min_abx.append(min(day_values_abx))
    max_abx.append(max(day_values_abx))
    
    # Placebo
    day_values_pla = []
    for i in range(len(days_pla)):
        if days_pla[i] == current_day:
            day_values_pla.append(bacteria_pla[i])
            
    mean_pla.append(sum(day_values_pla) / len(day_values_pla))
    min_pla.append(min(day_values_pla))
    max_pla.append(max(day_values_pla))
    
# 4. Making the graphs
figure, axes = plt.subplots()
#We convert the values in log10
mean_abx_log=[math.log10(x) for x in mean_abx] 
min_abx_log=[math.log10(x) for x in min_abx]
max_abx_log=[math.log10(x) for x in max_abx]
# Red for antibiotic
axes.plot(unique_days, mean_abx_log, color='red', linestyle='--', linewidth=1, label='Antibiotic')
axes.fill_between(unique_days, min_abx_log, max_abx_log, color='red', alpha=0.2)

# Blue for Placebo
mean_pla_log=[math.log10(x) for x in mean_pla]
min_pla_log=[math.log10(x) for x in min_pla]
max_pla_log=[math.log10(x) for x in max_pla]
axes.plot(unique_days, mean_pla_log, color='blue', linestyle='--', linewidth=1, label='Placebo')
axes.fill_between(unique_days, min_pla_log, max_pla_log, color='blue', alpha=0.2)

# Title, units and legend
axes.set_title('Fecal live bacteria', fontsize=12)
axes.set_xlabel('Washout day', fontsize=10)
axes.set_ylabel('log10(live bacteria/wet g)', fontsize=10)
axes.grid(True, linestyle='--')
figure.legend(loc='right')

# Saving
plt.savefig("images/fecal live bacteria graph")
plt.show()

#Violin graph
caecum_abx, caecum_pla = [], []
ileum_abx, ileum_pla = [], []

fd = open(INPUT_FILE, "r", encoding="utf-8")
line = fd.readline()
line = fd.readline()

while line != '':
    clean_line = line.replace('\n', '')
    if clean_line != '':
        data = clean_line.split(';')
        #Tell the program where to find each values
        treatment = data[2]
        day = int(data[5])
        site = data[8]
        bacteria = float(data[9])
        
        
        if day == 0:
            if site.lower() == 'caecum':
                #The caecum list
                if treatment == "Antibiotic":
                    caecum_abx.append(bacteria)
                elif treatment == "Placebo":
                    caecum_pla.append(bacteria)
            elif site.lower() == 'ileum':
                #The Ileum list
                if treatment == "Antibiotic":
                    ileum_abx.append(bacteria)
                elif treatment == "Placebo":
                    ileum_pla.append(bacteria)
                    
    line = fd.readline()
fd.close()


# Caecum graph
caecum_pla_log = [math.log10(x) for x in caecum_pla] #We transform the values in log10
caecum_abx_log = [math.log10(x) for x in caecum_abx]
fig_caecum, ax_caecum = plt.subplots()
data_caecum = [caecum_pla_log, caecum_abx_log]
box_caecum = ax_caecum.boxplot(data_caecum, labels=['Placebo', 'ABX'], patch_artist=True)
box_caecum["boxes"][0].set_facecolor("blue")
box_caecum["boxes"][0].set_alpha(0.3)
box_caecum["boxes"][1].set_facecolor("red")
box_caecum["boxes"][1].set_alpha(0.3)


# We draw each points
ax_caecum.scatter([1] * len(caecum_pla_log), caecum_pla_log, color='blue', alpha=0.4, s=50, label='Placebo')
ax_caecum.scatter([2] * len(caecum_abx_log), caecum_abx_log, color='red', alpha=0.4, s=50, label='ABX')

ax_caecum.set_title('Cecal live bacteria', fontsize=14)
ax_caecum.set_xlabel('Treatment', fontsize=12)
ax_caecum.set_ylabel('log10(live bacteria/wet g)', fontsize=12)
ax_caecum.grid(True, linestyle='--')
ax_caecum.legend(loc='right')
plt.savefig("images/caecum graph")
plt.show()


#Ileum graph
ileum_pla_log = [math.log10(x) for x in ileum_pla] #We transform the evalues in log10
ileum_abx_log = [math.log10(x) for x in ileum_abx]
fig_ileum, ax_ileum = plt.subplots()
data_ileum = [ileum_pla_log, ileum_abx_log]
box_ileum = ax_ileum.boxplot(data_ileum, labels=['Placebo', 'ABX'], patch_artist=True)
box_ileum["boxes"][0].set_facecolor("blue")
box_ileum["boxes"][0].set_alpha(0.3)
box_ileum["boxes"][1].set_facecolor("red")
box_ileum["boxes"][1].set_alpha(0.3)

# We draw each points
ax_ileum.scatter([1] * len(ileum_pla_log), ileum_pla_log, color='blue', alpha=0.4, s=50, label='Placebo')
ax_ileum.scatter([2] * len(ileum_abx_log), ileum_abx_log, color='red', alpha=0.4, s=50, label='ABX')

ax_ileum.set_title('Ileal live bacteria', fontsize=14)
ax_ileum.set_xlabel('Treatment', fontsize=12)
ax_ileum.set_ylabel('log10(live bacteria/wet g)', fontsize=12)
ax_ileum.grid(True, linestyle='--')
ax_ileum.legend(loc='right')
plt.savefig("images/Ileum graph")
plt.show()


#CSV files
#Fecal
fd_out_fecal = open("output/fecal_filtered.csv", "w", encoding="utf-8")
fd_out_fecal.write("mouse_id;treatment;experimental_day;counts_live_bacteria\n")
for i in range(len(days_abx)):
    fd_out_fecal.write(f"{mouse_abx[i]};Antibiotic;{days_abx[i]};{bacteria_abx[i]}\n")
for i in range(len(days_pla)):
    fd_out_fecal.write(f"{mouse_pla[i]};Placebo;{days_pla[i]};{bacteria_pla[i]}\n")
fd_out_fecal.close()

# Caecum
fd_out_caecum = open("output/caecum_filtered.csv", "w", encoding="utf-8")
fd_out_caecum.write("treatment;counts_live_bacteria\n")
for val in caecum_abx:
    fd_out_caecum.write(f"Antibiotic;{val}\n")
for val in caecum_pla:
    fd_out_caecum.write(f"Placebo;{val}\n")
fd_out_caecum.close()

#Ileum
fd_out_ileum = open("output/ileum_filtered.csv", "w", encoding="utf-8")
fd_out_ileum.write("treatement;counts_live_bacteria\n")
for val in ileum_abx:
    fd_out_ileum.write(f"Antibiotic;{val}\n")
for val in ileum_pla:
    fd_out_ileum.write(f"Placebo;{val}\n")
fd_out_ileum.close()
    
    