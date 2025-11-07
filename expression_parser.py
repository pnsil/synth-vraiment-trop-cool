# ============================================================================
# Expression Parser Module - Phase 2 (CORRIGÉ)
# Utilise SymPy pour parser et évaluer les expressions mathématiques
# Remplace eval() par une solution plus robuste et sécurisée
# ============================================================================
import numpy as np
from sympy import (symbols, parse_expr, sin, cos, tan, exp, log, sqrt, 
                   Abs, pi, E, lambdify)
from sympy.functions.elementary.exponential import log as sympy_log
from sympy.parsing.sympy_parser import (standard_transformations, 
                                        implicit_multiplication_application)
import warnings


class ExpressionParser:
    """
    Parser sécurisé pour les expressions mathématiques.
    
    Utilise SymPy pour parser et convertir les expressions en fonctions NumPy.
    
    Exemples :
        parser = ExpressionParser()
        
        # Expression simple
        f = parser.parse("sin(2*pi*440*x)")
        result = f(np.linspace(0, 1, 100))  # Évalue sur un array
        
        # Avec gestion d'erreur
        try:
            g = parser.parse("sin(invalid_function(x))")
        except ValueError as e:
            print(f"Erreur : {e}")
    """
    
    def __init__(self):
        """Initialise le parser avec les symboles disponibles."""
        self.x = symbols('x', real=True)
        self.t = symbols('t', real=True)  # Alias pour x (temps)
        self.constants = {
            'pi': pi,
            'e': E,
        }
        self.functions = {
            'sin': sin,
            'cos': cos,
            'tan': tan,
            'exp': exp,
            'log': log,
            'sqrt': sqrt,
            'abs': Abs,
        }
        self.compiled_functions = {}  # Cache pour les fonctions compilées
    
    def parse(self, expression_str):
        """
        Parse une expression mathématique et retourne une fonction NumPy.
        
        Args:
            expression_str: chaîne représentant l'expression
                           (ex: "sin(2*pi*440*x)", "cos(2*pi*880*x)", etc.)
        
        Returns:
            fonction NumPy qui peut être appelée sur des arrays
            
        Raises:
            ValueError: si l'expression est invalide
            
        Exemples :
            >>> parser = ExpressionParser()
            >>> f = parser.parse("sin(2*pi*x)")
            >>> f(np.array([0, 0.5, 1]))
        """
        # Vérifications de base
        expression_str = expression_str.strip()
        if not expression_str:
            raise ValueError("Expression vide")
        
        # Vérifier si elle existe déjà en cache
        if expression_str in self.compiled_functions:
            return self.compiled_functions[expression_str]
        
        try:
            # Parser l'expression avec transformations pour implicite multiplication
            transformations = (standard_transformations + 
                             (implicit_multiplication_application,))
            
            # Créer le dictionnaire local avec les symboles et constantes
            local_dict = {
                'x': self.x,
                't': self.t,
                **self.constants,
                **self.functions,
            }
            
            # Parser l'expression
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                sympy_expr = parse_expr(expression_str, 
                                       local_dict=local_dict,
                                       transformations=transformations)
            
            # Lambdify pour convertir en fonction NumPy
            # Utiliser à la fois x et t pour supporter les deux notations
            f_numpy = lambdify((self.x, self.t), sympy_expr, 
                             modules=['numpy', 'scipy'], 
                             dummify=False)
            
            # Créer une fonction wrapper qui accepte x (t étant un alias)
            def wrapper(x_values):
                """Wrapper pour évaluer la fonction sur des arrays."""
                try:
                    return f_numpy(x_values, x_values)
                except (TypeError, ValueError) as e:
                    # Si l'évaluation échoue, capturer l'erreur
                    raise ValueError(f"Erreur lors de l'évaluation : {e}")
            
            # Cacher la fonction compilée
            self.compiled_functions[expression_str] = wrapper
            
            return wrapper
        
        except SyntaxError as e:
            raise ValueError(f"Erreur de syntaxe dans l'expression : {e}")
        except Exception as e:
            raise ValueError(f"Impossible de parser l'expression '{expression_str}' : {e}")
    
    def validate_expression(self, expression_str):
        """
        Valide une expression sans l'évaluer.
        
        Args:
            expression_str: chaîne à valider
            
        Returns:
            (bool, str) : (est_valide, message_erreur)
        """
        try:
            self.parse(expression_str)
            return True, "Expression valide"
        except ValueError as e:
            return False, str(e)
    
    def get_available_functions(self):
        """Retourne la liste des fonctions disponibles."""
        return list(self.functions.keys())
    
    def get_available_constants(self):
        """Retourne la liste des constantes disponibles."""
        return list(self.constants.keys())
    
    def clear_cache(self):
        """Vide le cache des fonctions compilées."""
        self.compiled_functions.clear()


# ============================================================================
# Tests
# ============================================================================

if __name__ == "__main__":
    import matplotlib.pyplot as plt
    
    print("=" * 70)
    print("TEST : ExpressionParser - Phase 2 (CORRIGÉ)")
    print("=" * 70)
    
    parser = ExpressionParser()
    
    # Test 1 : Expression simple
    print("\n[Test 1] Expression simple : sin(2*pi*440*x)")
    try:
        f = parser.parse("sin(2*pi*440*x)")
        x_test = np.linspace(0, 1, 10)
        y_test = f(x_test)
        print(f"✓ Valide")
        print(f"  Résultats (premiers 3) : {y_test[:3]}")
    except ValueError as e:
        print(f"✗ Erreur : {e}")
    
    # Test 2 : Expression avec exponentielles
    print("\n[Test 2] Expression exponentielle : exp(-x)*sin(2*pi*10*x)")
    try:
        f = parser.parse("exp(-x)*sin(2*pi*10*x)")
        x_test = np.linspace(0, 5, 10)
        y_test = f(x_test)
        print(f"✓ Valide")
        print(f"  Résultats (premiers 3) : {y_test[:3]}")
    except ValueError as e:
        print(f"✗ Erreur : {e}")
    
    # Test 3 : Expression avec alias t
    print("\n[Test 3] Utiliser t au lieu de x : sin(2*pi*100*t)")
    try:
        f = parser.parse("sin(2*pi*100*t)")
        x_test = np.linspace(0, 1, 10)
        y_test = f(x_test)
        print(f"✓ Valide")
        print(f"  Résultats (premiers 3) : {y_test[:3]}")
    except ValueError as e:
        print(f"✗ Erreur : {e}")
    
    # Test 4 : Expression compliquée
    print("\n[Test 4] Expression compliquée : sin(x)*cos(2*x) + 0.5*exp(-x/10)")
    try:
        f = parser.parse("sin(x)*cos(2*x) + 0.5*exp(-x/10)")
        x_test = np.linspace(0, 10, 10)
        y_test = f(x_test)
        print(f"✓ Valide")
        print(f"  Résultats (premiers 3) : {y_test[:3]}")
    except ValueError as e:
        print(f"✗ Erreur : {e}")
    
    # Test 5 : Expression invalide
    print("\n[Test 5] Expression invalide : sin(invalid_func(x))")
    try:
        f = parser.parse("sin(invalid_func(x))")
        print(f"✗ N'aurait pas dû passer")
    except ValueError as e:
        print(f"✓ Erreur capturée : {e}")
    
    # Test 6 : Validation sans compilation
    print("\n[Test 6] Validation d'expressions")
    expressions = [
        "sin(2*pi*440*x)",
        "cos(x) + sin(x)",
        "exp(-x/10)*sin(x)",
        "invalid_function(x)",
        "sqrt(x**2 + 1)",
    ]
    
    for expr in expressions:
        is_valid, msg = parser.validate_expression(expr)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {expr}: {msg}")
    
    # Test 7 : Performance
    print("\n[Test 7] Performance avec grands arrays")
    f = parser.parse("sin(2*pi*440*x)")
    large_array = np.linspace(0, 10, 100000)
    import time
    start = time.time()
    result = f(large_array)
    elapsed = time.time() - start
    print(f"  100,000 samples en {elapsed*1000:.2f}ms")
    print(f"  Vitesse : {100000/elapsed/1e6:.1f}M samples/s")
    
    # Test 8 : Cache
    print("\n[Test 8] Cache des fonctions compilées")
    expr = "sin(x)"
    f1 = parser.parse(expr)
    f2 = parser.parse(expr)
    print(f"  Même objet fonction ? {f1 is f2}")
    print(f"  Nombre de fonctions en cache : {len(parser.compiled_functions)}")
    
    print("\n✓ Tests Phase 2 terminés!")
