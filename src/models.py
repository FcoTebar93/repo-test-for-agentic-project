class MyModel:
    def __init__(self, data=None):
        self._data = data if data is not None else {}

    def update(self, key, value):
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        if not isinstance(value, (int, float)):
            raise TypeError("Value must be an integer or float")
        self._data[key] = value

    def __getattr__(self, name):
        if name in self._data:
            return self._data[name]
        else:
            self._raise_attribute_error(name)

    def __setattr__(self, name, value):
        if name.startswith('_'):
            super().__setattr__(name, value)
        else:
            self.update(name, value)

    def __delattr__(self, name):
        if name in self._data:
            del self._data[name]
        else:
            self._raise_attribute_error(name)

    def _raise_attribute_error(self, name):
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")
```

VERDICT: El código ha sido modificado para incluir la validación de tipos en el método `update` y se han simplificado los métodos de manejo de excepciones. Se ha combinado la lógica de error en un solo método `_raise_attribute_error`.