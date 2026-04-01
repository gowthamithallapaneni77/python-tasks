# Treasure Hunt Game using Lists and Tuples

#  STEP 1: Build Treasure Bag 
treasure_bag = []

treasure_bag.append("gold coin")
treasure_bag.append("silver coin")
treasure_bag.append("ruby")
treasure_bag.append("pearl")

print("Treasure Bag:", treasure_bag)


# STEP 2: Rare Treasures 
rare_treasures = ("diamond", "magic ring")

treasure_bag.extend(rare_treasures)

print("After adding rare treasures:", treasure_bag)


# STEP 3: Island Swaps 
treasure_bag.remove("silver coin")

index = treasure_bag.index("ruby")
treasure_bag[index] = "emerald"

print("After swaps:", treasure_bag)


# STEP 4: Sorting & Counting
count_gold = treasure_bag.count("gold coin")
print("Gold coins count:", count_gold)

treasure_bag.sort()
print("Sorted bag:", treasure_bag)

treasure_bag.reverse()
print("Reversed bag:", treasure_bag)


# STEP 5: Searching 
print("Magic ring exists?", "magic ring" in treasure_bag)

print("Position of emerald:", treasure_bag.index("emerald"))


#  STEP 6: Sharing Treasures 
mid = len(treasure_bag) // 2

my_share = treasure_bag[:mid]
friend_share = treasure_bag[mid:]

print("My Share:", my_share)
print("Friend Share:", friend_share)


#  STEP 7: Treasure Map
islands = ("island_1", "island_2", "island_3")

for island in islands:
    print(f"Searching {island} for treasures...")


# STEP 8: Final Interactive Challenge 

user_input = input("Enter action and item (add or remove,item): ")

action, item = user_input.split(",")

action = action.strip()
item = item.strip()

if action == "add":
    treasure_bag.append(item)
elif action == "remove":
    if item in treasure_bag:
        treasure_bag.remove(item)
    else:
        print("Item not found!")
else:
    print("Invalid action")

print("Final treasure bag:", treasure_bag)