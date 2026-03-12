class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius: float) -> float:
        if celsius is None:
            raise ValueError("celsius cannot be None")
        try:
            return (celsius * 9 / 5) + 32
        except (ValueError, TypeError):
            raise ValueError("celsius cannot be converted to fahrenheit")

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit: float) -> float:
        if fahrenheit is None:
            raise ValueError("fahrenheit cannot be None")
        try:
            return (fahrenheit - 32) * 5 / 9
        except (ValueError, TypeError):
            raise ValueError("fahrenheit cannot be converted to celsius")

    @staticmethod
    def convert(temp: float, from_unit: str) -> float:
        if from_unit.upper() == "C":
            return TemperatureConverter.celsius_to_fahrenheit(temp)
        elif from_unit.upper() == "F":
            return TemperatureConverter.fahrenheit_to_celsius(temp)
        else:
            raise ValueError("from_unit must be C or F")
