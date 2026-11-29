
import functools

def valider_positif(*indices: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for idx in indices:
                if idx < len(args):
                    value = args[idx]
                    if not isinstance(value, (int, float)) or value <= 0:
                        raise ValueError(
                            f"L'argument {idx} doit être strictement positif"
                        )
            return func(*args, **kwargs)
        return wrapper
    return decorator


class Rectangle:
    def __init__(self, largeur, hauteur):
        if largeur <= 0 or hauteur <= 0:
            raise ValueError("La largeur et la hauteur doivent être positives")
        self.largeur = largeur
        self.hauteur = hauteur

    @valider_positif(1)
    def aire(self, facteur=1.0):
        return self.largeur * self.hauteur * facteur


# Test
rect = Rectangle(5, 3)

print("Aire :", rect.aire())
print("Aire avec facteur :", rect.aire(2))

try:
    print(rect.aire(-1))
except ValueError as e:
    print("Erreur :", e)

try:
    Rectangle(-5, 3)
except ValueError as e:
    print("Erreur :", e)
