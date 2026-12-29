class rectangular_prism:
   def __init__(self, length: int, width: int, height: int):
      self.length = length
      self.width = width
      self.height = height

   def calculate_surface_area(self) -> int:
      return 2 * ((self.length * self.width) + (self.length * self.height) + (self.width * self.height))

   def find_smallest_side_area(self) -> int:
      side_areas = [self.length * self.width, self.length * self.height, self.width * self.height]
      return min(side_areas)