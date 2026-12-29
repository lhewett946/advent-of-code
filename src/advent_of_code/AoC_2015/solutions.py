from .day1 import day1
from .day2 import day2

class solutions:
   def __init__(self):
      pass

   def main(self):
      day = input("Select the day you want to run:")
      match day:
         case "1":
            day_one = day1()
            print ("Running Day 1, Part 1")
            day_one.part1()
            print ("Running Day 1, Part 2")
            day_one.part2()
         case "2":
            day_two = day2()
            print ("Running Day 2, Part 1")
            day_two.part1()
            print ("Running Day 2, Part 2")
            day_two.part2()
         case _:
            print ("Day not found")