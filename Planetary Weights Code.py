#Name: Veronica Botyan
#Assignment: Planetary Weights
#Reflection: I really liked the sensation of being able to finally code my own program assignment. I also liked the relatively easy way that it was done.
#   Personally, I struggled with the formatting of the weights' texts and the double-checking if I made any typos. Also with the aligning part. I used tabs to make them perfect!
#   I used Python's format to align the output of the code. The "10 sets the total width" and the ".2f" means that the number will be rounded to two decimal places.
#   Share exactly three things I learned:
#1. I learned to correctly name constants with all caps to signal that that value never changes.
#2. I learned to correctly assign variables.
#3. I learned to correctly type out the calculations paragraph below, so the output will give weights for all planets.
MERCURY_GRAVITY_VB = 0.38
VENUS_GRAVITY_VB = 0.91
MOON_GRAVITY_VB = 0.165
MARS_GRAVITY_VB = 0.38
JUPITER_GRAVITY_VB = 2.34
SATURN_GRAVITY_VB = 0.93
URANUS_GRAVITY_VB = 0.92
NEPTUNE_GRAVITY_VB = 1.12
PLUTO_GRAVITY_VB = 0.066

s_name = input("Enter Your Name HERE")
f_earthWeight = float(input("Enter Your Weight in pounds HERE"))

f_mercuryWeight = f_earthWeight * MERCURY_GRAVITY_VB
f_venusWeight = f_earthWeight * VENUS_GRAVITY_VB
f_moonWeight = f_earthWeight * MOON_GRAVITY_VB
f_marsWeight = f_earthWeight * MARS_GRAVITY_VB
f_jupiterWeight = f_earthWeight * JUPITER_GRAVITY_VB
f_saturnWeight = f_earthWeight * SATURN_GRAVITY_VB
f_uranusWeight = f_earthWeight * URANUS_GRAVITY_VB
f_neptuneWeight = f_earthWeight * NEPTUNE_GRAVITY_VB
f_plutoWeight = f_earthWeight * PLUTO_GRAVITY_VB

print()
print(s_name + ", here are your weights on our Solar System's planets:")
print()
print("Weight on Mercury:\t", format(f_mercuryWeight, "10.2f"))
print("Weight on Venus:\t", format(f_venusWeight, "10.2f"))
print("Weight on Moon:\t \t", format(f_moonWeight, "10.2f"))
print("Weight on Mars:\t \t", format(f_marsWeight, "10.2f"))
print("Weight on Jupiter:\t", format(f_jupiterWeight, "10.2f"))
print("Weight on Saturn:\t", format(f_saturnWeight, "10.2f"))
print("Weight on Uranus:\t", format(f_uranusWeight, "10.2f"))
print("Weight on Neptune:\t", format(f_neptuneWeight, "10.2f"))
print("Weight on Pluto:\t", format(f_plutoWeight, "10.2f"))

                                
