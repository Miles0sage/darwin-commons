class asas(object):
    def b(self):
        self.name = "Berkhan"
        return self # Return self to allow method chaining or direct attribute access on the instance

a = asas()
a.b().name
