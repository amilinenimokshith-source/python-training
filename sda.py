# --- The Space Bounty Hunter Game ---

# Introduction
print(" WELCOME TO GALACTIC BOUNTY HUNTER! ")
print("----------------------------------------")
print("You are Captain Nova, piloting the Star Blade spaceship.")
print("Your mission: Capture the space pirate, Crimson Nebula.")
print()

# First decision
print("Your radar pings! Two planets are nearby where the pirate might hide.")
choice1 = input("Do you fly to the Ice Planet or the Lava Planet? (type ICE or LAVA): ")

# Checking the first choice
if choice1.upper() == "ICE":
    print("\n You land on the freezing Ice Planet.")
    print("A giant space yeti blocks your path!")
    choice2 = input("Do you try to SNEAK past it or FIGHT it? (type SNEAK or FIGHT): ")
    
    if choice2.upper() == "SNEAK":
        print("\n Success! You tiptoed right past the sleeping yeti.")
        print("You find Crimson Nebula's secret hideout and arrest him! You win!")
    else:
        print("\n Oh no! The yeti heard your footsteps and froze your ship. Game Over!")

elif choice1.upper() == "LAVA":
    print("\n You arrive at the bubbling Lava Planet.")
    print("A local alien trader offers to sell you a map to the pirate's base.")
    choice3 = input("Do you BUY the map for 50 credits or REFUSE? (type BUY or REFUSE): ")
    
    if choice3.upper() == "BUY":
        print("\n🎉 The map is accurate! It leads you straight to Crimson Nebula.")
        print("You trick him into a trap and capture him! You win!")
    else:
        print("\n️Without a map, you get lost in a maze of volcanoes. Game Over!")

else:
    print("\n You flew too fast and missed both planets! Game Over!")

print("----------------------------------------")
print("Thanks for playing Galactic Bounty Hunter!")
