# TP1_python
exercice 1 


<img width="259" height="40" alt="image" src="https://github.com/user-attachments/assets/ccb04382-dad4-4d99-97d4-a13653a8c3b8" />


Dans cet exercice, j'ai créé une classe `CompteurPage` pour gérer les visites de plusieurs pages web. J'ai utilisé un attribut de classe `total_visites` pour compter le nombre total de visites et des attributs d'instance pour stocker le nom et le nombre de visites de chaque page. J'ai également créé des méthodes pour ajouter une visite et afficher les statistiques.

exercice 2


<img width="335" height="33" alt="image" src="https://github.com/user-attachments/assets/a822f823-7b65-4ed8-8fbe-0d446afaa2e4" />



Dans cet exercice, j'ai créé une classe `Article` pour gérer les informations d'un article, notamment sa référence, sa désignation, son prix et son stock. J'ai implémenté une méthode pour calculer la valeur totale du stock et une autre pour ajouter une quantité au stock avec une validation afin d'éviter les valeurs négatives. J'ai également utilisé la méthode spéciale `__str__` pour afficher les informations de l'article.

exercice3

<img width="339" height="40" alt="image" src="https://github.com/user-attachments/assets/13316e74-824f-4434-8ea2-0e94c93f2d56" />



Dans cet exercice, j'ai créé deux classes : `Contact` pour stocker les informations des contacts et `Carnet` pour gérer une liste de contacts. J'ai utilisé la propriété `@property` pour obtenir l'initiale du nom, ainsi que des méthodes pour ajouter et rechercher des contacts. J'ai également utilisé `__len__` pour connaître le nombre total de contacts.

exercice 4 
<img width="349" height="46" alt="image" src="https://github.com/user-attachments/assets/1359e109-d801-4c67-9c27-4222de2a3d4f" />


Dans cet exercice, j'ai créé une classe `Cercle` pour calculer l'aire et le périmètre d'un cercle. J'ai utilisé l'encapsulation avec l'attribut `_rayon` et les propriétés `@property` et `@rayon.setter` pour contrôler l'accès au rayon et empêcher l'utilisation de valeurs négatives ou nulles.

exercice 5 

<img width="128" height="34" alt="image" src="https://github.com/user-attachments/assets/ea38a6f6-da66-4208-ad08-a8eebfe09aa7" />



Dans cet exercice, j'ai créé une classe `JournalTaches` pour gérer l'enregistrement des tâches dans un fichier texte. J'ai utilisé les méthodes spéciales `__enter__` et `__exit__` pour ouvrir et fermer automatiquement le fichier avec l'instruction `with`. J'ai également ajouté une méthode pour enregistrer les tâches dans le journal.


exercice 6 

<img width="72" height="38" alt="image" src="https://github.com/user-attachments/assets/4d4b25f7-42c6-4a8b-b43d-edb394351a3b" />



Dans cet exercice, j'ai créé une classe `Convertisseur` pour effectuer des conversions entre l'euro et le dirham. J'ai utilisé une méthode statique `@staticmethod` pour convertir les euros en dirhams et des méthodes de classe `@classmethod` pour modifier le taux de change et convertir les dirhams en euros. Cela permet d'utiliser les méthodes sans créer d'instance.


exercice 7 

<img width="328" height="43" alt="image" src="https://github.com/user-attachments/assets/fbd0a589-37a0-41b2-9cf1-a049e9e275d2" />



Dans cet exercice, j'ai créé une classe `Ressource` pour comprendre le cycle de vie d'un objet en Python. J'ai utilisé le constructeur `__init__` pour afficher la création de la ressource et le destructeur `__del__` pour afficher sa destruction. J'ai également utilisé `del` et le module `gc` pour observer la libération de la mémoire.

EXERCICE 8 

<img width="140" height="53" alt="image" src="https://github.com/user-attachments/assets/f2d99e5e-f794-4399-909a-61bf4ff7025e" />



Dans cet exercice, j'ai créé une classe `Vecteur2D` pour manipuler des vecteurs à deux dimensions. J'ai redéfini les méthodes spéciales `__add__`, `__sub__`, `__mul__` et `__eq__` afin de personnaliser les opérations d'addition, de soustraction, de multiplication par un scalaire et de comparaison entre deux vecteurs. J'ai également utilisé `__repr__` pour représenter les objets.

exercice 9 

<img width="404" height="55" alt="image" src="https://github.com/user-attachments/assets/94402d57-904c-4405-b5d9-7ffc5d0337e9" />


Dans cet exercice, j'ai utilisé le décorateur `@dataclass` pour créer une classe `Produit` qui stocke les informations d'un produit. Ce décorateur génère automatiquement certaines méthodes comme `__init__`, `__repr__` et `__eq__`. J'ai utilisé `field(default_factory=list)` pour donner à chaque produit sa propre liste de tags, ainsi qu'une méthode pour calculer sa valeur totale.

exercice 10 

<img width="326" height="53" alt="image" src="https://github.com/user-attachments/assets/3fb0087f-3138-4b68-8fc1-7f1889007c09" />

Dans cet exercice, j'ai créé un décorateur `valider_positif` pour vérifier que certains arguments d'une fonction ou méthode sont des nombres strictement positifs. J'ai utilisé `functools.wraps` pour conserver les informations de la fonction originale, puis appliqué le décorateur à la méthode `aire` de la classe `Rectangle` afin de contrôler son facteur avant son exécution. J'ai également ajouté une vérification de la largeur et de la hauteur dans le constructeur.


