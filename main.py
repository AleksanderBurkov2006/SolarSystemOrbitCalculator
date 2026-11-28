import pandas as pd
import math
# Table series for the name and the distance
class Planet:
    def __init__(self, name, distanceToTheSun):
        self.name = name
        self.distanceToTheSun = distanceToTheSun
    # Method to print the planet
    def __str__(self):
        return f"{self.name}: {self.distanceToTheSun} AU from the sun"
    # function that will show the distance in the meters
    def calculatedistanceinmeters(self):
        distance = self.distanceToTheSun * 1.5 * math.pow(10, 11)
        return distance
    # function to calculate the orbital period of the planet using Kepler's third law
    def calculateOrbitalPeriod(self):
        distanceInMeters = self.calculatedistanceinmeters()
        constant = 1.327 * math.pow(10, 20)
        result = math.sqrt(((4*math.pow(math.pi,2))/constant)*math.pow(distanceInMeters, 3))
        seconds_in_year = 365*24*3600
        final_result = result / seconds_in_year
        return final_result


def bubble_sort_distance(array):
        for i in range(len(array) - 1):
            for j in range(i + 1, len(array)):
                if array[i].calculateOrbitalPeriod() > array[j].calculateOrbitalPeriod():
                    array[i], array[j] = array[j], array[i]
        return array

if __name__ == "__main__":
    mercury = Planet("Mercury", 0.39)
    venus = Planet("Venus", 0.72)
    earth = Planet("Earth", 1)
    mars = Planet("Mars", 1.52)
    jupiter = Planet("Jupiter", 5.20)
    saturn = Planet("Saturn", 9.58)
    uranus = Planet("Uranus", 19.2)
    neptune = Planet("Neptune", 30.1)
    planets_in_the_solar_system = ["mercury", "venus", "mars", "jupiter", "saturn", "earth", "uranus", "neptune"]
    planets_user_inputs = []
    planet_user_inputs_distance = []

    while True:
        user_input = input("Enter the name of the planet in the solar system: ")

        match user_input:
            case "mercury":
                planets_user_inputs.append(mercury)
            case "venus":
                planets_user_inputs.append(venus)
            case "earth":
                planets_user_inputs.append(earth)
            case "mars":
                planets_user_inputs.append(mars)
            case "jupiter":
                planets_user_inputs.append(jupiter)
            case "saturn":
                planets_user_inputs.append(saturn)
            case "uranus":
                planets_user_inputs.append(uranus)
            case "neptune":
                planets_user_inputs.append(neptune)
        if user_input == "stop":
            for planet in planets_user_inputs:
                distance = planet.calculateOrbitalPeriod()
            sorted_planets = bubble_sort_distance(planets_user_inputs)
            dictionary = {
                "Planet": [planet.name for planet in sorted_planets],
                "Orbital Period (years)": [planet.calculateOrbitalPeriod() for planet in sorted_planets],
            }
            table_series = pd.DataFrame(dictionary, index=[i+1 for i in range(len(planets_user_inputs))])
            print(table_series)
            table_series.to_csv("Planets.csv")
            break

