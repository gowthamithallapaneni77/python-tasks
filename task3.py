# Kingdom Management System using Python Dictionaries
# Baahubali Kingdom

# STEP 1: Create Kingdom 
kingdom = {
    "king": "Bhallaladeva",
    "castle": "Mahishmati",
    "gold": 500,
    "army": ["warriors", "archers", "elephants"]
}

print("Initial Kingdom:", kingdom)


# STEP 2: Access 
print("\nKing:", kingdom["king"])
print("Army:", kingdom["army"])
print("Queen:", kingdom.get("queen"))


#STEP 3: Update 
kingdom["gold"] += 250
kingdom["queen"] = "Sivagami"
kingdom["castle"] = "Royal Palace of Mahishmati"
kingdom["has_war_elephants"] = True

print("\nAfter Update:", kingdom)


# STEP 4: Delete
kingdom["army"].remove("elephants")
del kingdom["queen"]

removed_gold = kingdom.pop("gold")
print("\nGold taken for war preparation:", removed_gold)

print("\nAfter Deletion:", kingdom)


#  STEP 5: Search 
print("\nGold exists?", "gold" in kingdom)
print("Keys:", kingdom.keys())
print("Values:", kingdom.values())
print("Items:", kingdom.items())


#  STEP 6: Villages 
kingdom["villages"] = {
    "Kuntala": {"population": 120, "crops": ["rice", "millets"]},
    "Amburi": {"population": 80, "crops": ["spices"]},
    "Mahendra": {"population": 200, "crops": ["wheat", "corn"]}
}

print("\nPopulation of Amburi:", kingdom["villages"]["Amburi"]["population"])

kingdom["villages"]["Kuntala"]["crops"].append("sugarcane")
kingdom["villages"]["Mahendra"]["population"] += 50

print("\nVillages:", kingdom["villages"])


# STEP 7: Loop 
print("\nKingdom Data:")
for k, v in kingdom.items():
    print(k, ":", v)

print("\nVillage Details:")
for name, data in kingdom["villages"].items():
    print(f"Village {name} has {data['population']} people and grows {data['crops']}")


# STEP 8: Army Stats 
army_stats = {
    "Baahubali": 500,
    "Bhallaladeva": 450,
    "Katappa": 300
}

army_stats["Bhallaladeva"] += 50

strongest = max(army_stats, key=army_stats.get)
print("\nStrongest Warrior:", strongest)

army_stats.pop("Katappa")

print("Army Strength:", army_stats)


#  STEP 9: Events 
print("\n--- Kingdom Events ---")

# Festival
kingdom["gold"] = kingdom.get("gold", 0) + 200
print("Festival in Mahishmati! Gold increased:", kingdom["gold"])

# Plague
kingdom["villages"]["Kuntala"]["population"] -= 20
print("Plague affected Kuntala:", kingdom["villages"]["Kuntala"])

# War
army_stats.pop("Bhallaladeva", None)
army_stats["Baahubali"] -= 50
print("War outcome:", army_stats)

# Alliance
kingdom["alliance"] = "Kuntala Kingdom"
print("Alliance formed:", kingdom)


user_input = input(
    "Enter: warrior_name,strength,village,population,crop1;crop2,remove_village: "
)

name, strength, v, p, crops, r = user_input.split(",")

strength = int(strength)
p = int(p)
crops = crops.split(";")

# Add warrior
army_stats[name] = strength

# Add village
kingdom["villages"][v] = {
    "population": p,
    "crops": crops
}

# Remove village
kingdom["villages"].pop(r, None)

print("Final Kingdom:", kingdom)
print("Final Army:", army_stats)