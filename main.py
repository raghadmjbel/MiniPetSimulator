from pet import Pet

pet = Pet("Luna", 10)

print("Pet Name:", pet.name)
print("Energy Level:", pet.energy_level)
pet.feed_pet()
print("Energy Level after feeding:", pet.energy_level)
