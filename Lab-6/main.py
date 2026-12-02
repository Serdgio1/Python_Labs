class Lamp:
    def __init__(self, radiation_power, energy_consumption, service_life):
        self.radiation_power = radiation_power
        self.energy_consumption = energy_consumption
        self.service_life = service_life

    def calculate_days(self):
        return self.service_life / 8

    def calculare_efficiency(self):
        return self.radiation_power / self.energy_consumption

    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError

        return self.energy_consumption + other.energy_consumption


class FluorescentLamp(Lamp):
    def __init__(self, radiation_power, energy_consumption, service_life, tube_length):
        super().__init__(radiation_power, energy_consumption, service_life)
        self.tube_length = tube_length

    def calculare_efficiency(self):
        return self.radiation_power / self.energy_consumption


class Spotlight(Lamp):
    def __init__(self, radiation_power, energy_consumption, service_life, beam_angle):
        super().__init__(radiation_power, energy_consumption, service_life)
        self.beam_angle = beam_angle

    def calculare_efficiency(self):
        return self.radiation_power / self.energy_consumption


def main():
    lamp1 = FluorescentLamp(40, 50, 1000, 120)
    lamp2 = FluorescentLamp(35, 45, 8000, 90)

    spotlight1 = Spotlight(200, 250, 5000, 30)
    spotlight2 = Spotlight(300, 350, 6000, 45)

    print(lamp1.calculate_days())
    print(lamp1.calculare_efficiency())

    print(spotlight1.calculare_efficiency())
    print(spotlight1.calculate_days())

    print(lamp1 + lamp2)
    print(spotlight1 + spotlight2)

    try:
        print(lamp1 + spotlight2)
    except TypeError:
        print('error')


if __name__ == '__main__':
    main()
