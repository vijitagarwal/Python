print("*objects", sep=' ', end='\n', file=None, flush=False) #default syntax

#reading file
f = open("geeksforgeeks.txt", "r")
print(f.read())
f.close()


# This example prints output to the error stream instead of the default output stream.
import sys
company = "GFG"
loc = "Noida"
mail = "contact@gfg.org"
print(company, loc, mail, file=sys.stderr)