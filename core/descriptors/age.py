from core.descriptors.positive import PositiveNumber


class AgeDescriptor(PositiveNumber):
    def __set__(
        self,
        instance,
        value
    ):
        super().__set__(instance, value)
        if instance.__dict__[self.name] > 120:
            instance.__dict__[self.name] = 120
