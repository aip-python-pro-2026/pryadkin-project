class PositiveNumber:
    def __get__(
        self,
        instance,
        owner
    ) -> int:
        if instance is None:
            return 0
        if instance.__dict__[self.name] < 0:
            instance.__dict__[self.name] = -instance.__dict__[self.name]
        return instance.__dict__[self.name]

    def __set__(
        self,
        instance,
        value
    ) -> None:
        if value < 0:
            instance.__dict__[self.name] = -value
            return
        instance.__dict__[self.name] = value

    def __delete__(self, obj: object) -> None:
        pass

    def __set_name__(
        self,
        obj,
        name
    ) -> None:
        self.name = name

